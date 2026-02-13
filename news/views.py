from django.shortcuts import render, get_object_or_404
from .models import NewsArticle


def news_list(request):
    articles = NewsArticle.objects.filter(is_published=True)
    featured = articles.filter(is_featured=True).first()
    return render(request, 'news/list.html', {'articles': articles, 'featured': featured})


def news_detail(request, slug):
    article = get_object_or_404(NewsArticle, slug=slug, is_published=True)
    return render(request, 'news/detail.html', {'article': article})
