import requests
import json
from tmdbv3api import TMDb, Movie

tmdb = TMDb()
tmdb.api_key = '426e4b0131b2b899a7f4e5ab9e92b7f4'
tmdb.language = 'ko-KR'
movie_api = Movie()

# 기존 영화 리스트
input_json_path = 'C:/python/프로젝트/movie_web/data/movie.json'

with open(input_json_path, 'r', encoding='utf-8') as f:
    movies = json.load(f)


for m in movies:
    try:
        # TMDB 검색
        results = movie_api.search(m['title'])
        if results:
            info = results[0]
            m['overview'] = info.overview if info.overview else "줄거리 정보 없음"
            m['rating'] = info.vote_average if info.vote_average else "평점 정보 없음"
        else:
            m['overview'] = "줄거리 정보 없음"
            m['rating'] = "평점 정보 없음"
    except Exception as e:
        print(f"[Error] {m['title']}: {e}")
        m['overview'] = "줄거리 정보 없음"
        m['rating'] = "평점 정보 없음"

# 예매 링크도 추가 (네이버 영화 검색 기준)
from urllib.parse import quote_plus
for m in movies:
    title_encoded = quote_plus(m['title'])
    m['booking_url'] = f"https://movie.naver.com/search/result.naver?query={title_encoded}"

# JSON 파일로 저장
with open('C:/python/프로젝트/movie_web/data/movie_overview.json', 'w', encoding='utf-8') as f:
    json.dump(movies, f, indent=2, ensure_ascii=False)

print("✅ movie_overview.json 생성 완료")
