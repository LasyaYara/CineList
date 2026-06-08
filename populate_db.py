#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from api.models import Movie

movies_data = [
    {
        'imdb_id': 'tt0111161',
        'title': 'The Shawshank Redemption',
        'year': '1994',
        'poster_url': 'https://image.tmdb.org/t/p/w500/q6725aR8Zs4IwGxSnJ7mp5_c3Eb.jpg'
    },
    {
        'imdb_id': 'tt0068646',
        'title': 'The Godfather',
        'year': '1972',
        'poster_url': 'https://image.tmdb.org/t/p/w500/3bhkrj58Vtu7enYsRolD1fZdja1.jpg'
    },
    {
        'imdb_id': 'tt1375666',
        'title': 'Inception',
        'year': '2010',
        'poster_url': 'https://image.tmdb.org/t/p/w500/qJ2tW6WMUDux911r6m7haRef0WH.jpg'
    },
    {
        'imdb_id': 'tt0816692',
        'title': 'Interstellar',
        'year': '2014',
        'poster_url': 'https://image.tmdb.org/t/p/w500/rAiYTfKGqDCRIIqo664sY9XZIvQ.jpg'
    },
]

for movie_data in movies_data:
    movie, created = Movie.objects.get_or_create(
        imdb_id=movie_data['imdb_id'],
        defaults={
            'title': movie_data['title'],
            'year': movie_data['year'],
            'poster_url': movie_data['poster_url']
        }
    )
    if created:
        print(f"Created: {movie.title}")
    else:
        print(f"Already exists: {movie.title}")

print("\nDatabase population complete!")
