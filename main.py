import requests
import pprint
news = input('Enter what u want to find: ')
api = '32e2924acc6d4381974fe985d9856675'
url = f'https://newsapi.org/v2/everything?q={news}&apiKey={api}'
r = requests.get(url).json()
pprint.pprint(r)

# https://newsapi.org/v2/everything?q=Russia&apiKey=32e2924acc6d4381974fe985d9856675