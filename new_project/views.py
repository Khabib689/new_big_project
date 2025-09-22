from django.shortcuts import render
from .models import New, Category


def all_news(request):
    all_news = New.object.all()
    context = {
        'news':all_news
    }
    return render(request, )


