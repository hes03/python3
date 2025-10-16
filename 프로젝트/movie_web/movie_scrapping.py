import os
import json
import requests
from bs4 import BeautifulSoup

def create_soup(url):
    res = requests.get(url)
    res.raise_for_status()
    soup = BeautifulSoup(res.text, 'lxml')
    return soup


def movie():
    url = 'https://m.moviechart.co.kr/rank/realtime/index/image'
    soup = create_soup(url)

    movies = soup.find_all('li', class_='movieBox-item')

    movie_list = []  # JSON에 저장할 리스트

    for movie in movies:
        title_tag = movie.find('div', class_='movie-title')
        img_tag = movie.find('img')

        if not title_tag or not img_tag:
            continue

        title = title_tag.get_text(strip=True)
        img_url = img_tag['src']

        print(f'{title}')
        print(f'{img_url}\n')

        movie_list.append({
            'title': title,
            'image_url': img_url
        })

    # JSON 파일로 저장
    file_name = 'C:/python/프로젝트/movie_web/data/movie.json'
    with open(file_name, 'w', encoding='utf8') as file:
        json.dump(movie_list, file, indent='\t', ensure_ascii=False)


if __name__ == '__main__':
    movie()
