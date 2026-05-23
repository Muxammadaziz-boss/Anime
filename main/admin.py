# pyrefly: ignore [missing-import]
from django.contrib import admin
from . import models


class AnimeCardAdmin(admin.ModelAdmin):
    list_display = ('title', 'release_status', 'release_date', 'episodes', 'views')
    list_filter = ('release_status',)
    search_fields = ('title', 'description', 'genres')


admin.site.register(models.Banner)
admin.site.register(models.Anime_card, AnimeCardAdmin)
admin.site.register(models.TopAnimes, AnimeCardAdmin)
admin.site.register(models.Recomendations, AnimeCardAdmin)
