from django.http import JsonResponse
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from .models import Movie, Watchlist, WatchlistMovie
import requests
import json
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login

SAMPLE_MOVIES = [
    {'Title': 'Inception', 'Year': '2010', 'imdbID': 'tt1375666', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/qJ2tW6WMUDux911r6m7haRef0WH.jpg'},
    {'Title': 'Interstellar', 'Year': '2014', 'imdbID': 'tt0816692', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/rAiYTfKGqDCRIIqo664sY9XZIvQ.jpg'},
    {'Title': 'The Dark Knight', 'Year': '2008', 'imdbID': 'tt0468569', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/qJ2tW6WMUDux911r6m7haRef0WH.jpg'},
    {'Title': 'The Matrix', 'Year': '1999', 'imdbID': 'tt0133093', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/f89U3ADr1oiB1s9GkdPOEpXUk5H.jpg'},
    {'Title': 'Avengers Endgame', 'Year': '2019', 'imdbID': 'tt4154796', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/or06FQrMM17dJEYvkwvj5BjO3kU.jpg'},
    {'Title': 'Avatar', 'Year': '2009', 'imdbID': 'tt0468569', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/jRXYRAr7oJGmqwusFGCaai8wTEb.jpg'},
    {'Title': 'Titanic', 'Year': '1997', 'imdbID': 'tt0120338', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/9xjZS2rlWlDMERs7Vl6xks2CWUe.jpg'},
    {'Title': 'Forrest Gump', 'Year': '1994', 'imdbID': 'tt0109830', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/arw3497DB9IPwonb9ON6exbQNwt.jpg'},
    {'Title': 'The Shawshank Redemption', 'Year': '1994', 'imdbID': 'tt0111161', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/q6y0Go1tsGEsmtFryDOJo3dEmqu.jpg'},
    {'Title': 'Pulp Fiction', 'Year': '1994', 'imdbID': 'tt0110912', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/dM2w364MScsjFjS91ChM4QiouHj.jpg'},
    {'Title': 'The Godfather', 'Year': '1972', 'imdbID': 'tt0068646', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/3bhkrj58Vtu7enYsRolD1cjexjs.jpg'},
    {'Title': 'The Godfather Part II', 'Year': '1974', 'imdbID': 'tt0071562', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/tHbMIcEVjncmUEC5r6z6hsydX6E.jpg'},
    {'Title': 'The Dark Knight Rises', 'Year': '2012', 'imdbID': 'tt1345836', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/1MYWMKp64CsT8O9aQjGHehz87St.jpg'},
    {'Title': 'Fight Club', 'Year': '1999', 'imdbID': 'tt0137523', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/fCayJrkfRaCRmWaQE3dcstqFAeb.jpg'},
    {'Title': 'Gladiator', 'Year': '2000', 'imdbID': 'tt0172495', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/ehZWKxW26Pxelv4VJPFVrw2Jdjn.jpg'},
    {'Title': 'Jurassic Park', 'Year': '1993', 'imdbID': 'tt0107290', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/39gSuWK6KWr5ecYkOB1FtdrO61U.jpg'},
    {'Title': 'Terminator 2', 'Year': '1991', 'imdbID': 'tt0103064', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/8DQzSFhM9vYg7MG8ynAmZjVwzO9.jpg'},
    {'Title': 'Total Recall', 'Year': '1990', 'imdbID': 'tt0100354', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/7H5eVNWzPpx5mBQrKdB0PH9JzKA.jpg'},
    {'Title': 'The Hunger Games', 'Year': '2012', 'imdbID': 'tt1392170', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/mAifr7Q5iy5kDQQeE1 jLCkNspP.jpg'},
    {'Title': 'Divergent', 'Year': '2014', 'imdbID': 'tt1840463', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/fJkWMW7IEgq9mTEo8YwlPHaEGqA.jpg'},
    {'Title': 'The Maze Runner', 'Year': '2014', 'imdbID': 'tt1790864', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/cSp3m8ZwBUGknockTT1GyMt8ZAu.jpg'},
    {'Title': 'Inception', 'Year': '2010', 'imdbID': 'tt1375666', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/qJ2tW6WMUDux911r6m7haRef0WH.jpg'},
    {'Title': 'Interstellar', 'Year': '2014', 'imdbID': 'tt0816692', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/rAiYTfKGqDCRIIqo664sY9XZIvQ.jpg'},
    {'Title': 'Tenet', 'Year': '2020', 'imdbID': 'tt6723592', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/k68nPLbIST6NP96jLstomlrr3z5.jpg'},
    {'Title': 'Oppenheimer', 'Year': '2023', 'imdbID': 'tt15398776', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/8Gxv8gSZDMIA0X1MVXrv6mwkcnx.jpg'},
    {'Title': 'Barbie', 'Year': '2023', 'imdbID': 'tt1517268', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/iuFNMS8U5cb5xaTifel6I-4W4H.jpg'},
    {'Title': 'Killers of the Flower Moon', 'Year': '2023', 'imdbID': 'tt5348222', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/DKB9KA0dHXwSehMtnOVo7bu1DlH.jpg'},
    {'Title': 'Dune Part Two', 'Year': '2024', 'imdbID': 'tt13156000', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/rRe5KUtzVAEXS1NnvWMr8P2k5sJ.jpg'},
    {'Title': 'Deadpool & Wolverine', 'Year': '2024', 'imdbID': 'tt9376612', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/bXi6ILmRI1stWIg9R5msVuaAe4.jpg'},
    {'Title': 'Inside Out 2', 'Year': '2024', 'imdbID': 'tt22454164', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/dhMWSnlMQv2RyPIG8xa0x8dYsPs.jpg'},
    {'Title': 'Crazy Rich Asians', 'Year': '2018', 'imdbID': 'tt3104988', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/lB8tJcjbow0ZM9VV0l5aKEKlNMY.jpg'},
    {'Title': 'Black Panther', 'Year': '2018', 'imdbID': 'tt1825683', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/uxzzceQH16E28u0ziszFCMheWjj.jpg'},
    {'Title': 'Captain America', 'Year': '2011', 'imdbID': 'tt0458339', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/RYMX2exvpIWUxzzr7ujXN7EXpl0.jpg'},
    {'Title': 'Iron Man', 'Year': '2008', 'imdbID': 'tt0371746', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/78lPtwv72eTNqFW9COBYI0dWDJa.jpg'},
    {'Title': 'Thor', 'Year': '2011', 'imdbID': 'tt0800369', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/prSZX8e7gIWyR1Q0x04jV8dcddi.jpg'},
    {'Title': 'Ant-Man', 'Year': '2015', 'imdbID': 'tt0478970', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/rQaYvXfsxvJ0B1QrNcWbtDh84Yc.jpg'},
    {'Title': 'Doctor Strange', 'Year': '2016', 'imdbID': 'tt1211837', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/ngBYc6LLJQzsW0hWOo1IAj2zwKj.jpg'},
    {'Title': 'Spider-Man', 'Year': '2002', 'imdbID': 'tt0145487', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/gh4cZoUY0KNjMcjte2JCXquI89A.jpg'},
    {'Title': 'Thanos', 'Year': '2019', 'imdbID': 'tt4154756', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/7WsyChQLT1NyjQwLs51eqjSnRKp.jpg'},
    {'Title': 'Guardians of the Galaxy', 'Year': '2014', 'imdbID': 'tt2015381', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/r7vmZHLiCf7SMl89syzRQcaT8qb.jpg'},
    {'Title': 'X-Men', 'Year': '2000', 'imdbID': 'tt0120903', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/PouJWfDzHRkSKca78UNS5wVMwJ9.jpg'},
    {'Title': 'Fantastic Four', 'Year': '2005', 'imdbID': 'tt0379225', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/NuORKe43B1DvierSasKNDZ51byK.jpg'},
    {'Title': 'Daredevil', 'Year': '2003', 'imdbID': 'tt0287978', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/39zbqS5sxDHi0nAFaclkfJKscCJ.jpg'},
    {'Title': 'Hulk', 'Year': '2003', 'imdbID': 'tt0286716', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/d96bBBqWTWmPvD0F6i9C5BnOLVu.jpg'},
    {'Title': 'Blade', 'Year': '1998', 'imdbID': 'tt0120611', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/qMlISwwwgEVkNvNbEKvfnR1K8Hk.jpg'},
    {'Title': 'Ghost Rider', 'Year': '2007', 'imdbID': 'tt0440665', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/4Z2UNvsJ4vs1PiMiW2drVsSuamF.jpg'},
    {'Title': 'Punisher', 'Year': '2004', 'imdbID': 'tt0330793', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/4wzfVvs8MvLHvhBr87MAHzvxvVp.jpg'},
    {'Title': 'Silver Surfer', 'Year': '2007', 'imdbID': 'tt0379225', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/NuORKe43B1DvierSasKNDZ51byK.jpg'},
    {'Title': 'Wolverine', 'Year': '2013', 'imdbID': 'tt1430132', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/SjI4P49Y3XYiwqVgxLHrPPYb2KP.jpg'},
    {'Title': 'Deadpool', 'Year': '2016', 'imdbID': 'tt1431045', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/lNRs52JoM40bO9qoNjVeSBVrVr3.jpg'},
    {'Title': 'Deadpool 2', 'Year': '2018', 'imdbID': 'tt5463162', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/to0spRl1CMDvyUYi6i3xYi4tqG.jpg'},
    {'Title': 'Logan', 'Year': '2017', 'imdbID': 'tt3315342', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/lHb4OhBLpFr8qbmlJJhcb9bVZFa.jpg'},
    {'Title': 'The Last Stand', 'Year': '2013', 'imdbID': 'tt1300074', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/VEjZJKN7x4WqPxp4l7xPv0p7qTh.jpg'},
    {'Title': 'Days of Future Past', 'Year': '2014', 'imdbID': 'tt1877832', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/iwJlqSvWnc6iBl3s41hWplDQexI.jpg'},
    {'Title': 'Apocalypse', 'Year': '2016', 'imdbID': 'tt3385516', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/4wJcN76uyZsI0N9RKPIYfHMXqkH.jpg'},
    {'Title': 'Dark Phoenix', 'Year': '2019', 'imdbID': 'tt6085499', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/5TqnN3V9jdMErnJlYKakyhB9Eep.jpg'},
    {'Title': 'X-Men First Class', 'Year': '2011', 'imdbID': 'tt1270798', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/pLnHp42MWx3bO4O4CxpIalIV33D.jpg'},
    {'Title': 'New Mutants', 'Year': '2020', 'imdbID': 'tt3155394', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/6eA6mJp2kzYo9pVVk6A21VqVNBG.jpg'},
    {'Title': 'Eternals', 'Year': '2021', 'imdbID': 'tt9032400', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/mHlLmMkmHicljIHcNfXYS4r0H9s.jpg'},
    {'Title': 'Shang-Chi', 'Year': '2021', 'imdbID': 'tt9676338', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/1BIoJGKbXjdFDAqUEsA2VIIDVaL.jpg'},
    {'Title': 'Spider-Man No Way Home', 'Year': '2021', 'imdbID': 'tt10872600', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/1g0dhYtq4Ccou4OV4lessTcoezY.jpg'},
    {'Title': 'Doctor Strange Multiverse', 'Year': '2022', 'imdbID': 'tt9419884', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/9cqNuIac9PPMw3tnvXDmbYgy33U.jpg'},
    {'Title': 'Thor Love Thunder', 'Year': '2022', 'imdbID': 'tt10648342', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/NyesFyqzVKABJ0JNA0J0r4lege5.jpg'},
    {'Title': 'Black Widow', 'Year': '2021', 'imdbID': 'tt3480822', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/ON5QdlHQd3AhHUVj74ZAwDtfScK.jpg'},
    {'Title': 'Captain Marvel', 'Year': '2019', 'imdbID': 'tt4154664', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/Atalx8BgkrMI3EM7AQS62GaYMud.jpg'},
    {'Title': 'Avengers Infinity War', 'Year': '2018', 'imdbID': 'tt4154756', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/lFSSLAsVkDKq6LEzjGycj1zgAlm.jpg'},
    {'Title': 'Ant-Man Wasp', 'Year': '2018', 'imdbID': 'tt5095030', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/SVIPqSGJxqkbtFgXwjAO5nHr7KR.jpg'},
    {'Title': 'Captain America Civil War', 'Year': '2016', 'imdbID': 'tt3498820', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/lFSSLAsVkDKq6LEzjGycj1zgAlm.jpg'},
    {'Title': 'Thor Ragnarok', 'Year': '2017', 'imdbID': 'tt3501632', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/kahJvFngo6z2zp4kV0ML0g8X8J5.jpg'},
    {'Title': 'Doctor Strange', 'Year': '2016', 'imdbID': 'tt1211837', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/ngBYc6LLJQzsW0hWOo1IAj2zwKj.jpg'},
    {'Title': 'Guardians 2', 'Year': '2017', 'imdbID': 'tt5118282', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/c8Q0odU5udrMEoFBJF3B1i5SANo.jpg'},
    {'Title': 'Homecoming', 'Year': '2017', 'imdbID': 'tt2250912', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/c24sv2weTHPsmDgreIWiO8I5O03.jpg'},
    {'Title': 'Far From Home', 'Year': '2019', 'imdbID': 'tt6814692', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/lczvXiKZnt5z8IVrd6XcG7IoKVh.jpg'},
    {'Title': 'Iron Man 2', 'Year': '2010', 'imdbID': 'tt1228705', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/6YkMzW6V58Hfbm6jDmPfMnx9Z1q.jpg'},
    {'Title': 'Iron Man 3', 'Year': '2013', 'imdbID': 'tt1300854', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/5ufIktXnXUe6aV6J9A0e5LPLdsX.jpg'},
    {'Title': 'Avatar 2', 'Year': '2022', 'imdbID': 'tt1630029', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/t6HIqrRAclMCA60NsSmeqe9RmNV.jpg'},
    {'Title': 'Avatar 3', 'Year': '2024', 'imdbID': 'tt9674490', 'Type': 'movie', 'Poster': 'https://image.tmdb.org/t/p/w500/1g0dhYtq4Ccou4OV4lessTcoezY.jpg'},
]

# Search movies from OMDB
def search_movies(request):
    query = request.GET.get('q', '').strip()
    if not query:
        return JsonResponse({'error': 'No search query'}, status=400)

    if not settings.OMDB_API_KEY:
        filtered = [movie for movie in SAMPLE_MOVIES if query.lower() in movie['Title'].lower() or query.lower() in movie.get('Year', '').lower() or query.lower() in movie.get('imdbID', '').lower()]
        return JsonResponse({
            'results': filtered or SAMPLE_MOVIES,
            'warning': 'OMDB API key is not configured. Using fallback movie data.'
        })

    try:
        response = requests.get('http://www.omdbapi.com/', params={
            'apikey': settings.OMDB_API_KEY,
            's': query
        }, timeout=10)
    except requests.RequestException as exc:
        return JsonResponse({'results': SAMPLE_MOVIES, 'warning': f'OMDB request failed: {exc}'})

    data = response.json()
    if response.status_code != 200 or data.get('Response') == 'False':
        error_msg = data.get('Error', 'OMDB request failed')
        if 'invalid api key' in error_msg.lower() or 'incorrect' in error_msg.lower():
            return JsonResponse({'results': SAMPLE_MOVIES, 'warning': 'OMDB API key invalid. Using fallback movie data.'})
        return JsonResponse({'results': SAMPLE_MOVIES, 'warning': error_msg})

    movies = data.get('Search', [])
    return JsonResponse({'results': movies})

# Get all watchlists
@csrf_exempt
def get_watchlists(request):
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Authentication required'}, status=401)

    watchlists = Watchlist.objects.filter(owner=request.user).order_by('-created_at').values('id', 'name', 'created_at')
    return JsonResponse({'watchlists': list(watchlists)})

# Create a watchlist
@csrf_exempt
def create_watchlist(request):
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Authentication required'}, status=401)

    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)

    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)

    name = data.get('name')
    if not name:
        return JsonResponse({'error': 'Watchlist name is required'}, status=400)

    wl = Watchlist.objects.create(name=name, owner=request.user)
    return JsonResponse({'id': wl.id, 'name': wl.name})

# Watchlist detail, update name, delete watchlist
@csrf_exempt
def watchlist_detail(request, watchlist_id):
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Authentication required'}, status=401)

    try:
        watchlist = Watchlist.objects.get(id=watchlist_id, owner=request.user)
    except Watchlist.DoesNotExist:
        return JsonResponse({'error': 'Watchlist not found'}, status=404)

    if request.method == 'GET':
        return JsonResponse({'id': watchlist.id, 'name': watchlist.name})
    elif request.method in ('PUT', 'PATCH'):
        data = json.loads(request.body)
        name = data.get('name')
        if name:
            watchlist.name = name
            watchlist.save()
        return JsonResponse({'id': watchlist.id, 'name': watchlist.name})
    elif request.method == 'DELETE':
        watchlist.delete()
        return JsonResponse({'message': 'Watchlist deleted'})
    else:
        return JsonResponse({'error': 'Method not allowed'}, status=405)

# Add movie to watchlist
@csrf_exempt
def add_movie(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)

    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)

    imdb_id = data.get('imdb_id')
    title = data.get('title')
    watchlist_id = data.get('watchlist_id')

    if not imdb_id or not title or not watchlist_id:
        return JsonResponse({'error': 'Missing required movie or watchlist information'}, status=400)

    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Authentication required'}, status=401)

    movie, _ = Movie.objects.get_or_create(
        imdb_id=imdb_id,
        defaults={
            'title': title,
            'year': data.get('year', ''),
            'poster_url': data.get('poster_url', ''),
        }
    )

    try:
        watchlist = Watchlist.objects.get(id=watchlist_id, owner=request.user)
    except Watchlist.DoesNotExist:
        return JsonResponse({'error': 'Watchlist not found'}, status=404)

    entry, created = WatchlistMovie.objects.get_or_create(
        watchlist=watchlist,
        movie=movie,
        defaults={'status': 'planned'}
    )

    if not created:
        return JsonResponse({'message': 'Movie is already in the watchlist.', 'entry_id': entry.id})

    return JsonResponse({'message': 'Movie added!', 'entry_id': entry.id})

# Get all movies from database with sorting
def get_all_movies(request):
    sort_by = request.GET.get('sort', '-year')  # Default: newest first
    try:
        movies = Movie.objects.all().order_by(sort_by).values('id', 'title', 'imdb_id', 'year', 'poster_url')
    except Exception:
        # Fallback if sort parameter is invalid
        movies = Movie.objects.all().order_by('-year').values('id', 'title', 'imdb_id', 'year', 'poster_url')
    return JsonResponse({'movies': list(movies)})

@csrf_exempt
def remove_movie(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)

    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Authentication required'}, status=401)

    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)

    watchlist_id = data.get('watchlist_id')
    imdb_id = data.get('imdb_id')

    if not watchlist_id or not imdb_id:
        return JsonResponse({'error': 'watchlist_id and imdb_id are required'}, status=400)

    try:
        watchlist = Watchlist.objects.get(id=watchlist_id, owner=request.user)
    except Watchlist.DoesNotExist:
        return JsonResponse({'error': 'Watchlist not found'}, status=404)

    try:
        movie = Movie.objects.get(imdb_id=imdb_id)
    except Movie.DoesNotExist:
        return JsonResponse({'error': 'Movie not found'}, status=404)

    deleted, _ = WatchlistMovie.objects.filter(watchlist=watchlist, movie=movie).delete()
    if deleted:
        return JsonResponse({'message': 'Movie removed from watchlist'})
    return JsonResponse({'error': 'Movie was not part of this watchlist'}, status=404)

# Get recommended movies (newest + most relevant)
def get_recommendations(request):
    # Get 8 newest movies as recommendations, ordered by year then title for consistency
    recommendations = Movie.objects.all().order_by('-year', 'title')[:8].values('id', 'title', 'imdb_id', 'year', 'poster_url')
    return JsonResponse({'recommendations': list(recommendations)})

# Get all movies from database
def get_watchlist_movies(request, watchlist_id):
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Authentication required'}, status=401)

    try:
        Watchlist.objects.get(id=watchlist_id, owner=request.user)
    except Watchlist.DoesNotExist:
        return JsonResponse({'error': 'Watchlist not found'}, status=404)

    entries = WatchlistMovie.objects.filter(
        watchlist_id=watchlist_id
    ).select_related('movie')
    
    movies = [{
        'title': e.movie.title,
        'imdb_id': e.movie.imdb_id,
        'poster': e.movie.poster_url,
        'status': e.status,
        'rating': e.rating,
    } for e in entries]
    
    return JsonResponse({'movies': movies})

# Register a new user
@csrf_exempt
def register(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)

    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)

    username = data.get('username')
    email = data.get('email')
    password = data.get('password')

    if not username or not email or not password:
        return JsonResponse({'error': 'Username, email, and password are required'}, status=400)

    if User.objects.filter(username=username).exists():
        return JsonResponse({'error': 'Username already taken'}, status=400)

    first_name = ''
    if ' ' in username and '@' not in username:
        first_name = username.split(' ')[0]

    user = User.objects.create_user(
        username=username,
        email=email,
        password=password,
        first_name=first_name
    )
    return JsonResponse({'message': 'Account created!', 'user_id': user.id})

# Login
@csrf_exempt
def login_user(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)

    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)

    username = data.get('username')
    password = data.get('password')

    user = authenticate(request, username=username, password=password)
    if user is not None:
        login(request, user)
        return JsonResponse({
            'message': 'Login successful!',
            'user_id': user.id,
            'username': user.username,
            'first_name': user.first_name or '',
            'email': user.email
        })
    else:
        return JsonResponse({'error': 'Invalid username or password'}, status=401)

# Update user profile
@csrf_exempt
def update_profile(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)

    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)

    username = data.get('username')
    email = data.get('email')
    password = data.get('password')

    if request.user.is_authenticated:
        user = request.user
    else:
        user_id = data.get('user_id')
        if not user_id:
            return JsonResponse({'error': 'User ID is required'}, status=400)
        try:
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return JsonResponse({'error': 'User not found'}, status=404)

    if username:
        if User.objects.filter(username=username).exclude(id=user.id).exists():
            return JsonResponse({'error': 'Username already taken'}, status=400)
        user.username = username
        if ' ' in username and not user.first_name:
            user.first_name = username.split(' ')[0]

    if email:
        user.email = email

    if password:
        user.set_password(password)

    user.save()
    return JsonResponse({
        'message': 'Profile updated successfully!',
        'user_id': user.id,
        'username': user.username,
        'first_name': user.first_name or '',
        'email': user.email
    })
