from flask import Flask, render_template, request, jsonify, Blueprint
import pickle
import pandas as pd
from difflib import get_close_matches
from tmdbv3api import Movie, TMDb

overview_bp = Blueprint('overview', __name__, url_prefix='/overview')

@overview_bp.route('/data')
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

@overview_bp.route('/')
def overview():
    return render_template('index.html', pageName='overview.html', title='줄거리추천')
