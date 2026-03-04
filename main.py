import requests
from bs4 import BeautifulSoup
from datetime import datetime

KEYWORDS = ['дизайн', 'фото', 'web', 'python']

def get_fresh_articles():
    url = 'https://habr.com/ru/articles/'
    response = requests.get(url)

    if response.status_code != 200:
        print(f"Ошибка при загрузке страницы: {response.status_code}")
        return []
    soup = BeautifulSoup(response.text, 'html.parser')
    articles = soup.find_all('article', class_='tm-articles-list__item')

    result = []
    for article in articles:

    # заголовок
        title_tag = article.find('a', class_='tm-title__link')
        if not title_tag:
            continue
        title = title_tag.get_text(strip=True)
        link = 'https://habr.com' + title_tag['href']

    # дата
        time_tag = article.find('time')
        if time_tag and 'datetime' in time_tag.attrs:
            date_str = time_tag['datetime'][:10]
            datetime.strptime(date_str, '%Y-%m-%d')
            formatted_date = date_str
        else:
            formatted_date = 'Нет даты'

        if any(keyword.lower() in title.lower() for keyword in KEYWORDS):
            result.append({
                'date': formatted_date,
                'title': title,
                'link': link
            })

    return result


if __name__ == '__main__':

    matching_articles = get_fresh_articles()

    if matching_articles:
        for art in matching_articles:
            print(f"{art['date']} – {art['title']} – {art['link']}")
    else:
        print("Подходящих статей не найдено")