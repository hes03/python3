import requests
from bs4 import BeautifulSoup

def create_soup(url):
    res = requests.get(url)
    soup = BeautifulSoup(res.text, 'lxml')
    return soup

def movie():
    url = 'https://m.moviechart.co.kr/rank/realtime/index/image'
    soup = create_soup(url)
    titles = soup.find_all('div', attrs={'class':'movie-title'})
    
    for title in titles:
        name = title.getText()
        print(name)


if __name__=='__main__':
    movie()
