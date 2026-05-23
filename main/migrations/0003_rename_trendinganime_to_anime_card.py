from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('main', '0002_card_back_fields'),
    ]

    operations = [
        migrations.RenameModel(
            old_name='TrendingAnime',
            new_name='Anime_card',
        ),
        migrations.AlterField(
            model_name='anime_card',
            name='image',
            field=models.ImageField(upload_to='anime_card/'),
        ),
    ]
