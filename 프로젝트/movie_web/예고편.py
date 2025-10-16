import json
from tmdbv3api import TMDb, Movie
from difflib import get_close_matches

tmdb = TMDb()
tmdb.api_key = 'c668cda4cf75bf267ef2aeffa2da0341'  # ← 여기에 본인의 TMDb API 키 입력
tmdb.language = 'ko-KR'

movie_api = Movie()

# 예고편 유튜브 링크 가져오기
def get_trailer_url_by_title(title):
    try:
        results = movie_api.search(title)
        if not results:
            print(f"[❌ 검색 실패] {title}")
            return None
        movie_id = results[0].id
        videos = movie_api.videos(movie_id)
        for video in videos:
            if video['site'] == 'YouTube' and video['type'] == 'Trailer':
                return f"https://www.youtube.com/watch?v={video['key']}"
    except Exception as e:
        print(f"[⚠️ 에러] {title}: {e}")
    return None

# 기존 JSON 파일 불러오기
with open('movie_web/data/movie_overview.json', 'r', encoding='utf-8') as f:
    movie_list = json.load(f)

# 예고편 URL 추가
for movie in movie_list:
    if 'trailer_url' not in movie or not movie['trailer_url']:
        title = movie['title']
        trailer_url = get_trailer_url_by_title(title)
        movie['trailer_url'] = trailer_url
        print(f"[✅ 처리됨] {title} → {trailer_url}")

# 수정된 JSON 저장
with open('movie_web/data/movie_overview.json', 'w', encoding='utf-8') as f:
    json.dump(movie_list, f, ensure_ascii=False, indent=2)

print("\n🎉 모든 영화에 예고편 URL 추가 완료!")

