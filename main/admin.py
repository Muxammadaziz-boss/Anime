# pyrefly: ignore [missing-import]
from django.contrib import admin
from . import models

admin.site.register(models.Banner)
admin.site.register(models.TrendingAnime)
admin.site.register(models.TopAnimes)
admin.site.register(models.Recomendations)
