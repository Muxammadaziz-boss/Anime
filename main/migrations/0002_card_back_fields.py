# Generated manually to support editable card back content.

from django.db import migrations, models


def normalize_trending_status(apps, schema_editor):
    TrendingAnime = apps.get_model('main', 'TrendingAnime')
    for anime in TrendingAnime.objects.all():
        status = (anime.release_status or '').strip().lower()
        if status in {'active', 'ongoing', 'on going', 'davom etmoqda'}:
            anime.release_status = 'ongoing'
        else:
            anime.release_status = 'completed'
        anime.save(update_fields=['release_status'])


class Migration(migrations.Migration):

    dependencies = [
        ('main', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(normalize_trending_status, migrations.RunPython.noop),
        migrations.AlterField(
            model_name='trendinganime',
            name='description',
            field=models.TextField(blank=True, default=''),
        ),
        migrations.AlterField(
            model_name='trendinganime',
            name='release_date',
            field=models.CharField(blank=True, default='', max_length=50),
        ),
        migrations.AlterField(
            model_name='trendinganime',
            name='release_status',
            field=models.CharField(
                choices=[('ongoing', 'Ongoing'), ('completed', 'Tugallangan')],
                default='ongoing',
                max_length=50,
            ),
        ),
        migrations.AddField(
            model_name='topanimes',
            name='comments',
            field=models.CharField(blank=True, default='0', max_length=50),
        ),
        migrations.AddField(
            model_name='topanimes',
            name='description',
            field=models.TextField(blank=True, default=''),
        ),
        migrations.AddField(
            model_name='topanimes',
            name='genres',
            field=models.CharField(blank=True, default='', max_length=100),
        ),
        migrations.AddField(
            model_name='topanimes',
            name='release_date',
            field=models.CharField(blank=True, default='', max_length=50),
        ),
        migrations.AddField(
            model_name='topanimes',
            name='release_status',
            field=models.CharField(
                choices=[('ongoing', 'Ongoing'), ('completed', 'Tugallangan')],
                default='ongoing',
                max_length=50,
            ),
        ),
        migrations.AddField(
            model_name='recomendations',
            name='comments',
            field=models.CharField(blank=True, default='0', max_length=50),
        ),
        migrations.AddField(
            model_name='recomendations',
            name='episodes',
            field=models.CharField(blank=True, default='?', max_length=50),
        ),
        migrations.AddField(
            model_name='recomendations',
            name='release_status',
            field=models.CharField(
                choices=[('ongoing', 'Ongoing'), ('completed', 'Tugallangan')],
                default='ongoing',
                max_length=50,
            ),
        ),
        migrations.AddField(
            model_name='recomendations',
            name='views',
            field=models.CharField(blank=True, default='0', max_length=50),
        ),
        migrations.AlterField(
            model_name='recomendations',
            name='description',
            field=models.TextField(blank=True, default=''),
        ),
        migrations.AlterField(
            model_name='recomendations',
            name='release_date',
            field=models.CharField(blank=True, default='', max_length=50),
        ),
    ]
