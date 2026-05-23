from django.shortcuts import render
from .models import Banner, Recomendations, TopAnimes, Anime_card


def index_view(request):
    context = {
        'banners': Banner.objects.all(),
        'animes_card': Anime_card.objects.all(),
        'top_animes': TopAnimes.objects.all(),
        'recomendations': Recomendations.objects.all(),
    }
    return render(request, 'index.html', context)


def categories_view(request):
    context = {
        'animes_card': Anime_card.objects.all(),
        'top_animes': TopAnimes.objects.all(),
        'recomendations': Recomendations.objects.all(),
    }
    return render(request, 'categories.html', context)


def anime_details_view(request):
    return render(request, 'anime-details.html')


def anime_watching_view(request):
    return render(request, 'anime-watching.html')


def blog_view(request):
    return render(request, 'blog.html')


def blog_details_view(request):
    return render(request, 'blog-details.html')


def login_view(request):
    return render(request, 'login.html')


def signup_view(request):
    return render(request, 'signup.html')


def main_view(request):
    return render(request, 'main.html')
