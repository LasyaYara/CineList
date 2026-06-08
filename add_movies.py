#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from api.models import Movie

movies_data = [
    # Existing movies
    {'imdb_id': 'tt0111161', 'title': 'The Shawshank Redemption', 'year': '1994', 'poster_url': 'https://image.tmdb.org/t/p/w500/q6725aR8Zs4IwGxSnJ7mp5_c3Eb.jpg'},
    {'imdb_id': 'tt0068646', 'title': 'The Godfather', 'year': '1972', 'poster_url': 'https://image.tmdb.org/t/p/w500/3bhkrj58Vtu7enYsRolD1fZdja1.jpg'},
    {'imdb_id': 'tt1375666', 'title': 'Inception', 'year': '2010', 'poster_url': 'https://image.tmdb.org/t/p/w500/qJ2tW6WMUDux911r6m7haRef0WH.jpg'},
    {'imdb_id': 'tt0816692', 'title': 'Interstellar', 'year': '2014', 'poster_url': 'https://image.tmdb.org/t/p/w500/rAiYTfKGqDCRIIqo664sY9XZIvQ.jpg'},
    
    # New movies to add
    {'imdb_id': 'tt0109830', 'title': 'Forrest Gump', 'year': '1994', 'poster_url': 'https://image.tmdb.org/t/p/w500/clnuveK1gfB3QFejdVBL5hHXJPy.jpg'},
    {'imdb_id': 'tt0133093', 'title': 'The Matrix', 'year': '1999', 'poster_url': 'https://image.tmdb.org/t/p/w500/vM2awJ3isD4ZjHM1eKe5Fvmd4AJ.jpg'},
    {'imdb_id': 'tt0110912', 'title': 'Pulp Fiction', 'year': '1994', 'poster_url': 'https://image.tmdb.org/t/p/w500/d5iIlW_sdue48tlhjexsQHnck57.jpg'},
    {'imdb_id': 'tt0172495', 'title': 'Gladiator', 'year': '2000', 'poster_url': 'https://image.tmdb.org/t/p/w500/fowJS1DQTjn7h6iKVrCSSwq7T5R.jpg'},
    {'imdb_id': 'tt0211915', 'title': 'American Beauty', 'year': '1999', 'poster_url': 'https://image.tmdb.org/t/p/w500/wnSsvv1jJFy5vD9nwNhz4MRj2MR.jpg'},
    {'imdb_id': 'tt0482571', 'title': 'The Prestige', 'year': '2006', 'poster_url': 'https://image.tmdb.org/t/p/w500/8gC34oT1fS5oVc3e8nFHcEixrCR.jpg'},
    
    {'imdb_id': 'tt1345836', 'title': 'The Dark Knight', 'year': '2008', 'poster_url': 'https://image.tmdb.org/t/p/w500/1hksb9c57FF8HTWvIl2rG2gFYG.jpg'},
    {'imdb_id': 'tt2013293', 'title': 'Intouchables', 'year': '2011', 'poster_url': 'https://image.tmdb.org/t/p/w500/nRXO2SnOB20b83juQWI3tsApJZK.jpg'},
    {'imdb_id': 'tt2908446', 'title': 'Fury', 'year': '2014', 'poster_url': 'https://image.tmdb.org/t/p/w500/kVSY5T89PX4OcRWZvWGqXjN0kza.jpg'},
    {'imdb_id': 'tt0077416', 'title': 'Halloween', 'year': '1978', 'poster_url': 'https://image.tmdb.org/t/p/w500/w1gVJtPOt3dYVMwchMq0A575oKq.jpg'},
    {'imdb_id': 'tt0454876', 'title': 'The Pursuit of Happyness', 'year': '2006', 'poster_url': 'https://image.tmdb.org/t/p/w500/wvJJrn5lyUbnUbl0yUourVHSwJ.jpg'},
    
    {'imdb_id': 'tt1477041', 'title': 'The Social Network', 'year': '2010', 'poster_url': 'https://image.tmdb.org/t/p/w500/gzJbNMpvWvXgZ0o2u99eCzX4Rxu.jpg'},
    {'imdb_id': 'tt2488496', 'title': 'Star Wars: The Force Awakens', 'year': '2015', 'poster_url': 'https://image.tmdb.org/t/p/w500/NNH6oAQ4rtMVeGW310qyJ3x8d4Z.jpg'},
    {'imdb_id': 'tt0245429', 'title': 'Spirited Away', 'year': '2001', 'poster_url': 'https://image.tmdb.org/t/p/w500/39wmItQLFBB0rK2dkGnsfreIAlG.jpg'},
    {'imdb_id': 'tt0103064', 'title': 'Terminator 2: Judgment Day', 'year': '1991', 'poster_url': 'https://image.tmdb.org/t/p/w500/KSJ2zM7KX8kEYqEzWwVJMpoAvwF.jpg'},
    
    {'imdb_id': 'tt0121765', 'title': 'The Lord of the Rings: The Fellowship of the Ring', 'year': '2001', 'poster_url': 'https://image.tmdb.org/t/p/w500/6oom5QYQ23ggLx5.jpg'},
    {'imdb_id': 'tt0107290', 'title': 'Jurassic Park', 'year': '1993', 'poster_url': 'https://image.tmdb.org/t/p/w500/oU7Oq2kFAAlGqbU4VoAE36g4hoI.jpg'},
    {'imdb_id': 'tt0499549', 'title': 'Avatar', 'year': '2009', 'poster_url': 'https://image.tmdb.org/t/p/w500/jRXYj3sqQCVsND9QoGCnnB4yxkN.jpg'},
    {'imdb_id': 'tt0993846', 'title': 'The Wolf of Wall Street', 'year': '2013', 'poster_url': 'https://image.tmdb.org/t/p/w500/r0LZ0V9OTgThGXicMNAh1VLnJUG.jpg'},
    
    {'imdb_id': 'tt0120338', 'title': 'Titanic', 'year': '1997', 'poster_url': 'https://image.tmdb.org/t/p/w500/yF1eOkaYvwiORruoMKFcPnyIZN5.jpg'},
    {'imdb_id': 'tt0120815', 'title': 'Saving Private Ryan', 'year': '1998', 'poster_url': 'https://image.tmdb.org/t/p/w500/eJG5jqKDYVDyv2v0GrotkzIg474.jpg'},
]

added = 0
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
        print(f"✓ {movie.title}")
        added += 1

print(f"\nAdded {added} new movies! Total movies: {Movie.objects.count()}")
