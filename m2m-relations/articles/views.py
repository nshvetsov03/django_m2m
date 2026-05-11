from django.shortcuts import render
from .models import Article


def news_list(request):

    articles = Article.objects.prefetch_related('scopes__tag').all()
    return render(request, 'articles/news.html', {'object_list': articles})