from django.shortcuts import render
from .forms import NewsForm
import requests
from django.conf import settings
from django.core.paginator import Paginator

API_KEY = settings.NEWSAPI_KEY

def search_news(request):
    form = NewsForm(request.GET or None)
    articles = []
    error = None
    per_page = int(request.GET.get('per_page', 10))  # количество новостей на странице
    page_number = request.GET.get('page', 1)         # текущая страница

    if form.is_valid():
        query = form.cleaned_data['query']
        url = 'https://newsapi.org/v2/everything'
        params = {
            'q': query,
            'language': 'ru',  # или 'en'
            'pageSize': 100,   # максимально получить 100 новостей
            'apiKey': API_KEY
        }
        resp = requests.get(url, params=params)
        if resp.status_code == 200:
            data = resp.json()
            if data.get('articles'):
                paginator = Paginator(data['articles'], per_page)
                articles = paginator.get_page(page_number)
            else:
                error = f"По запросу «{query}» новостей не найдено."
        else:
            error = "Ошибка при обращении к NewsAPI."

    context = {
        'form': form,
        'articles': articles,
        'error': error,
        'per_page': per_page
    }
    return render(request, 'index.html', context)
