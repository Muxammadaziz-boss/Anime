from django.urls import path
from . import views

urlpatterns = [
    path('', views.index_view, name='index'),
    path('categories/', views.categories_view, name='categories'),
    path('anime-details/', views.anime_details_view, name='anime_details'),
    path('anime-watching/', views.anime_watching_view, name='anime_watching'),
    path('blog/', views.blog_view, name='blog'),
    path('blog-details/', views.blog_details_view, name='blog_details'),
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('main/', views.main_view, name='main'),
]
