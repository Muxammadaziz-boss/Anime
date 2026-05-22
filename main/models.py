# pyrefly: ignore [missing-import]
from django.db import models


class Banner(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='banners/')
    genres = models.CharField(max_length=100)

    def __str__(self):
        return self.title

class TrendingAnime(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='trending_anime/')
    views = models.CharField(max_length=50)
    episodes = models.CharField(max_length=50)
    rating = models.CharField(max_length=50)
    sub_or_dub = models.CharField(max_length=50)
    release_status = models.CharField(max_length=50)
    comments = models.CharField(max_length=50)
    likes = models.CharField(max_length=50)
    genres = models.CharField(max_length=100)
    release_date = models.CharField(max_length=50)

    def __str__(self):
        return self.title



class TopAnimes(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='top_animes/')
    views = models.CharField(max_length=50)
    episodes = models.CharField(max_length=50)
    # description = models.TextField()
    #rating = models.CharField(max_length=50)
    #sub_or_dub = models.CharField(max_length=50)
    #release_status = models.CharField(max_length=50)
    #comments = models.CharField(max_length=50)
    #likes = models.CharField(max_length=50)
    #genres = models.CharField(max_length=100)
    #release_date = models.CharField(max_length=50)

    def __str__(self):
        return self.title



class Recomendations(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='recomendations/')
    genres = models.CharField(max_length=100)
    release_date = models.CharField(max_length=50)

    def __str__(self):
        return self.title
    