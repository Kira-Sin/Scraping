from http.client import responses
import requests
import lxml
import bs4
from bs4 import BeautifulSoup

KEYWORDS = ['дизайн', 'фото', 'web', 'python']

response = requests.get('https://habr.com/ru/articles/')
soup = bs4.BeautifulSoup(response.text, features='lxml')

articles = soup.select_one('div.tm-articles-list')
#print(articles)

articles_list = articles.select('div.tm-article-snippet')
#print(len(articles_list))
#parsed_data = []

for articles in articles_list:
    link = 'https://habr.com' + articles.select_one('a.tm-title__link')['href']
    #print(link)
    response = requests.get(link)
    article_soup = bs4.BeautifulSoup(response.text, features='lxml')
    #Дата, Заголовок, Ссылка
    date = article_soup.select_one('time')['datetime']
    href = article_soup.select_one('h2',class_='tm-title tm-title_h2')
    title_href = href.text.strip()

    if KEYWORDS:
        date = date
        title_href = title_href
        link = link

        print(f'Дата: {date} - Заголовок: {title_href} - Ссылка: {link}')

#print(date)
#print(href)
#print(title_href)
#print(link)

#paarsed.append({
#'date':date,
#'href':href,
#'link':link,
#})
    