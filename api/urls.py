from django.urls import path
from . import views

urlpatterns = [
    path('search/', views.search_movies),
    path('movies/', views.get_all_movies),
    path('recommendations/', views.get_recommendations),
    # Fixed-string watchlist routes MUST come before the <int:watchlist_id> wildcard
    path('watchlists/', views.get_watchlists),
    path('watchlists/create/', views.create_watchlist),
    path('watchlists/add-movie/', views.add_movie),
    path('watchlists/remove-movie/', views.remove_movie),
    path('watchlists/<int:watchlist_id>/', views.watchlist_detail),
    path('watchlists/<int:watchlist_id>/movies/', views.get_watchlist_movies),
    path('register/', views.register),
    path('login/', views.login_user),
    path('profile/update/', views.update_profile),
]