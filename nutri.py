import requests
#import urllib.request
#import time
from bs4 import BeautifulSoup
#import numpy as np

# Set the URL you want to webscrape from
url = 'https://www.fourmilab.ch/hackdiet/e4/foodcalories.html'

# Connect to the URL
response = requests.get(url)

# Parse HTML and save to BeautifulSoup object¶
soup = BeautifulSoup(response.text, "html.parser") 

#print(soup.head.title)
all_foods = list(soup.find_all('th'))
all_cals = list(soup.find_all('td'))

del all_cals[0]
del all_cals[len(all_cals) - 1]

found = 0
food = 'House dressing'
food = input('What did you eat today?')
base_qty = 1
#base_unit = 'fl. oz.'

for j in range(len(all_foods)):
    all_foods[j] = all_foods[j].text.strip()
    all_cals[j] = all_cals[j].text.strip()
#    trim_food = str(all_foods[j])
#    trim_food = trim_food.replace('<th>','')
#    trim_food = trim_food.replace('</th>','')
#    all_foods[j] = trim_food.strip()
#    
#    trim_cals = str(all_cals[j+1])
#    trim_cals = trim_cals.replace('<td align=\"right\">','')
#    trim_cals = trim_cals.replace('<td>','')
#    trim_cals = trim_cals.replace('</td>','')
#    all_cals[j+1] = trim_cals.strip()

for i in range(len(all_foods)):
    if(food.upper() in all_foods[i].upper()):#food in all_foods[i]
        found = 1
        temp = all_foods[i].split(", ")
        temp2 = temp[len(temp)-1]
        base_unit = ''.join([i for i in temp2 if not i.isdigit()])
        base_qty = ''.join([i for i in temp2 if i.isdigit()])
        if base_qty == '':
            base_qty = 1
        msg = "What is the quantity of " + food + " consumed? (in " + base_unit + " )"
        qty = int(input(msg))
        cal = (int(all_cals[i]) * qty)/int(base_qty)
        print("The amount of calories consumed for", food, "(", qty, base_unit, ")", "is: ", cal, " Cals")