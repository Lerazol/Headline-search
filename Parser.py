import requests
import bs4
import json
import re


response = requests.get('https://habr.com/ru/articles/')
with open('index.html', 'w', encoding='utf-8') as file:
    file.write(response.text)

soup = bs4.BeautifulSoup(response.text, features='lxml')
pattern = r'python|код|работа|время'

all_blocks = soup.select('div.article-snippet')
parsed_data = []
for block in all_blocks:
    header = block.select_one('h2.tm-title a.tm-title__link span')
    title = header.text.strip()

    if re.search(pattern,title,re.IGNORECASE):
        link = block.select_one('a.tm-title__link')['href']
        time = block.select_one('time')['datetime']
        parsed_data.append({
                    'header': title,
                    'link': 'https://habr.com' + link,
                    'time': time
          })

if parsed_data:  # если список не пустой
    with open('titles.json', 'w', encoding='utf-8') as file:
        json.dump(parsed_data, file, ensure_ascii=False, indent=4)

else:  # если список пустой
    print(" Нужные заголовки не найдены. Файл не создан.")



