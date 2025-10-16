from flask import Flask, render_template, request, jsonify, json
import pickle, os
import pandas as pd
from difflib import get_close_matches
from tmdbv3api import Movie, TMDb

app = Flask(__name__, template_folder='temp', static_folder='static')

@app.route('/overview/data')
def sim_recommend():
    
    title = request.args.get('title', '').strip().lower()
    print(f"[요청된 영화] {title}")

    # 2️⃣ 영화 데이터 로드
    df = pd.read_csv('movie/movies.csv')
    df['title'] = df['title'].astype(str).str.strip().str.lower()

    # 3️⃣ 가장 비슷한 영화 제목 찾기
    matches = get_close_matches(title, df['title'], n=1, cutoff=0.5)
    if not matches:
        print("[검색 실패] 유사한 제목 없음")
        return jsonify({'error': f'"{title}"(와) 유사한 영화가 없습니다.'}), 404

    real_title = matches[0]
    print(f"[매칭된 영화 제목] {real_title}")

    # 4️⃣ 인덱스 찾기
    idx = df[df['title'] == real_title].index
    if len(idx) == 0:
        print("[에러] 인덱스 없음")
        return jsonify({'error': '해당 영화 인덱스를 찾을 수 없습니다.'}), 404
    idx = idx[0]

    # 5️⃣ 유사도 데이터 로드
    try:
        cosine_sim = pickle.load(open('movie/cosine_sim.pickle', 'rb'))
    except Exception as e:
        print("[에러] cosine_sim.pickle 불러오기 실패:", e)
        return jsonify({'error': '유사도 파일을 불러오지 못했습니다.'}), 500

    sim = cosine_sim[idx]
    sim = list(enumerate(sim))
    sim = sorted(sim, key=lambda x: x[1], reverse=True)
    sim = sim[1:13]
    index = [x[0] for x in sim]

    # 6️⃣ TMDB API 설정
    tmdb = TMDb()
    tmdb.api_key = 'c668cda4cf75bf267ef2aeffa2da0341'
    tmdb.language = 'ko-KR'
    movie = Movie()

    # 7️⃣ 영화 상세 정보 가져오기
    details = []
    for id in df.loc[index, 'id']:
        try:
            detail = movie.details(int(id))
            title_ko = detail.get('title', '제목 없음')
            poster_path = detail.get('poster_path')
            overview = detail.get('overview', '줄거리 없음')

            if not poster_path:
                print(f"[주의] 포스터 없음 → {title_ko}")
                poster = "/static/noimage.jpg"
            else:
                poster = f"https://image.tmdb.org/t/p/w500{poster_path}"

            details.append({
                'title': title_ko,
                'poster': poster,
                'overview': overview
            })
        except Exception as e:
            print(f"[에러] TMDB 요청 실패 (id={id}):", e)

    print(f"[추천 결과 개수] {len(details)}개")
    if not details:
        return jsonify({'error': '추천 결과가 없습니다. (포스터 없음 또는 API 문제)'}), 404

    # 8️⃣ JSON 응답
    return jsonify(details)

#감독/배우/장르 추천
@app.route('/soup/data')
def soup_recommend():
    title_input = request.args.get('title', '').strip().lower()

    # 데이터 로드
    df = pd.read_csv('movie/movies.csv')
    df['title_lower'] = df['title'].str.lower().str.strip()

    # 1️⃣ 제목 존재 여부 확인
    if title_input not in df['title_lower'].values:
        # 비슷한 제목 자동 탐색
        close = get_close_matches(title_input, df['title_lower'].values, n=3, cutoff=0.5)
        if close:
            suggestion = [df[df['title_lower'] == c]['title'].values[0] for c in close]
            msg = f'"{title_input}"(을)를 찾을 수 없습니다.<br>혹시 {", ".join(suggestion)} 중 하나를 찾으셨나요?'
        else:
            msg = f'"{title_input}"(을)를 찾을 수 없습니다.'
        return {'error': msg}, 404

    # 2️⃣ 추천 모델 로드
    cosine_sim = pickle.load(open('movie/cosine_sim2.pickle', 'rb'))
    idx = df[df['title_lower'] == title_input].index[0]
    sim = cosine_sim[idx]

    # 3️⃣ 유사도 정렬 및 상위 12개 선택
    sim = list(enumerate(sim))
    sim = sorted(sim, key=lambda x: x[1], reverse=True)
    sim = sim[1:13]
    index = [x[0] for x in sim]

    # 4️⃣ TMDB API로 영화 상세정보 가져오기
    tmdb = TMDb()
    tmdb.api_key = 'c668cda4cf75bf267ef2aeffa2da0341'  # 개인 키
    tmdb.language = 'ko-KR'
    movie = Movie()

    df_sel = df.loc[index, 'id']
    details = []
    for movie_id in df_sel:
        try:
            detail = movie.details(movie_id)
            title_ko = detail.get('title', '제목없음')
            overview = detail.get('overview', '줄거리 정보가 없습니다.')
            poster_path = detail.get('poster_path')
            poster = f'https://image.tmdb.org/t/p/w500{poster_path}' if poster_path else '/static/no_image.png'
            details.append({
                'title': title_ko,
                'poster': poster,
                'overview': overview
            })
        except Exception as e:
            print(f'Error loading movie {movie_id}:', e)

    return details

@app.route('/autocomplete')
def autocomplete():
    query = request.args.get('q', '').lower().strip()
    if not query:
        return jsonify([])

    df = pd.read_csv('movie/movies.csv')
    df['title_lower'] = df['title'].str.lower().str.strip()
    matches = df[df['title_lower'].str.contains(query)]['title'].tolist()
    return jsonify(matches[:10])

@app.route('/')
def index():
    # 1️⃣ 영화차트 JSON 파일 경로
    json_path = 'C:/python/프로젝트/movie_web/data/movie_overview.json'  

    movies = []
    if os.path.exists(json_path):
        with open(json_path, 'r', encoding='utf-8') as f:
            movies = json.load(f)
        movies = movies[:10]  # 상위 10개만 사용


    # index.html은 공통 레이아웃, home.html은 실제 내용
    return render_template(
        'index.html',
        pageName='home.html',
        title='영화 실시간 차트',
        movies=movies
    )

@app.route('/overview')
def overview():
    return render_template('index.html', pageName='overview.html', title='줄거리추천')

@app.route('/soup')
def soup():
    return render_template('index.html', pageName='soup.html', title='감독/배우/장르 추천')

if __name__=='__main__':
    app.run(port=5000, debug=True)
