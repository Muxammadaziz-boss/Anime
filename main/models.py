# pyrefly: ignore [missing-import]
from django.db import models


class AnimeCardMixin(models.Model):
    ONGOING = 'ongoing'
    COMPLETED = 'completed'

    RELEASE_STATUS_CHOICES = [
        (ONGOING, 'Ongoing'),
        (COMPLETED, 'Tugallangan'),
    ]

    description = models.TextField(blank=True, default='')
    release_status = models.CharField(
        max_length=50,
        choices=RELEASE_STATUS_CHOICES,
        default=ONGOING,
    )
    release_date = models.CharField(max_length=50, blank=True, default='')

    class Meta:
        abstract = True

    @property
    def is_ongoing(self):
        status = (self.release_status or '').strip().lower()
        return status in {'active', 'ongoing', 'on going', 'davom etmoqda'}

    @property
    def status_label(self):
        if self.is_ongoing:
            return 'Ongoing'
        return 'Tugallangan'

    @property
    def status_class(self):
        if self.is_ongoing:
            return 'is-ongoing'
        return 'is-completed'


class Banner(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='banners/')
    genres = models.CharField(max_length=100)

    def __str__(self):
        return self.title

class Anime_card(AnimeCardMixin):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='anime_card/')
    views = models.CharField(max_length=50)
    episodes = models.CharField(max_length=50)
    rating = models.CharField(max_length=50)
    sub_or_dub = models.CharField(max_length=50)
    comments = models.CharField(max_length=50)
    likes = models.CharField(max_length=50)
    genres = models.CharField(max_length=100)

    def __str__(self):
        return self.title



class TopAnimes(AnimeCardMixin):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='top_animes/')
    views = models.CharField(max_length=50)
    episodes = models.CharField(max_length=50)
    comments = models.CharField(max_length=50, blank=True, default='0')
    genres = models.CharField(max_length=100, blank=True, default='')
    #rating = models.CharField(max_length=50)
    #sub_or_dub = models.CharField(max_length=50)
    #comments = models.CharField(max_length=50)
    #likes = models.CharField(max_length=50)
    #genres = models.CharField(max_length=100)

    def __str__(self):
        return self.title



class Recomendations(AnimeCardMixin):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='recomendations/')
    views = models.CharField(max_length=50, blank=True, default='0')
    episodes = models.CharField(max_length=50, blank=True, default='?')
    comments = models.CharField(max_length=50, blank=True, default='0')
    genres = models.CharField(max_length=100)

    def __str__(self):
        return self.title
