import requests
from bs4 import BeautifulSoup
import re
import csv

ingredients_regex_pattern = r'^(?:\d+\.?\d*|½|¼)\s?(?:oz|g ?|tbsp|tsp|litres)?(?:\/| x )?(?:\d+?(?:oz|g|tbsp|tsp|litres))? '
serves_regex = r'Serves (\d+?)(?:–|-)(\d+?)'
file_path = 'H:/INGREDIENTS/all_recipies.csv'
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.5",
    "Accept-Encoding": "gzip, deflate, br",
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1",
    "TE": "Trailers",
}

urls = ["https://www.bbc.co.uk/food/recipes/nadiyas_dhal_45569",
        'https://www.bbc.co.uk/food/recipes/slow_cooker_chicken_soup_46213',
        'https://www.bbc.co.uk/food/recipes/gluten-free_ham_and_95654']

with open(file_path, 'r') as file:
    reader = csv.reader(file)
    column_0 = [row[0] for row in reader]

for url in urls:
    main_page_response = requests.get(url, headers=headers)
    ingredients_page_response = requests.get(url+'/shopping-list', headers=headers)

    if main_page_response.status_code == 200 and ingredients_page_response.status_code == 200:
        ingredients_soup = BeautifulSoup(ingredients_page_response.content, "html.parser")
        main_page_soup = BeautifulSoup(main_page_response.content, "html.parser")
        serves = main_page_soup.find('p', class_ ="recipe-metadata__serving")
        if serves:
            serves_matches = re.search(serves_regex, serves.text)
            serves_matches_1 = serves_matches.group(1)
            serves_matches_2 = serves_matches.group(2)
            serves_average = round((int(serves_matches_1) + int(serves_matches_2)) / 2, 1)    
            if serves_average.is_integer():
                serves_average = int(serves_average)

        recipe_name = ingredients_soup.find('h1').text
        ingredients = ingredients_soup.find_all('p',class_="shopping-list__ingredient")

        for i in ingredients:
            whole_row = i.text
            #print(whole_row)
            match = re.search(ingredients_regex_pattern, whole_row)
            if match:
                units = match.group().strip()
                ingredient = whole_row.replace(units, '').strip()
                if ',' in ingredient:
                    ingredient = ingredient.split(',')[0]
                print(f'{recipe_name} : {serves_average} : {ingredient} : {units}')
            else:
                x = 0
                if ',' in whole_row:
                    whole_row = whole_row.split(',')[0]
                print(f'{recipe_name} : {serves_average} : {whole_row} : 1')