from flask import Blueprint, jsonify, request, render_template
import pandas as pd
import pickle
from tmdbv3api import TMDb, Movie
from difflib import get_close_matches

soup_bp = Blueprint('soup', __name__, url_prefix='/soup')

@soup_bp.route('/data')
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

@soup_bp.route('/')
def soup():
    return render_template('index.html', pageName='soup.html', title='감독/배우/장르 추천')
