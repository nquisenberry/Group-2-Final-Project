from django.urls import path

from . import views

urlpatterns = [

    path(
        "",
        views.home,
        name="home"
    ),

    path(
        "register/",
        views.register,
        name="register"
    ),

    path(
        "login/",
        views.user_login,
        name="login"
    ),

    path(
    "logout/",
    views.user_logout,
    name="logout"
    ),

    path(
    "profile/",
    views.profile,
    name="profile"
    ),

    path(
        "movies/",
        views.movie_list,
        name="movie_list"
    ),

    path(
        "movies/<int:movie_id>/",
        views.movie_detail,
        name="movie_detail"
    ),

    path(
    "movies/<int:movie_id>/favorite/",
    views.add_favorite,
    name="add_favorite"
    ),

    path(
    "movies/<int:movie_id>/dislike/",
    views.add_dislike,
    name="add_dislike"
    ),

    path(
    "recommendations/",
    views.recommendations,
    name="recommendations"
    ),

    path(
    'movies/<int:movie_id>/remove-favorite/',
    views.remove_favorite,
    name='remove_favorite'),

path(
    'movies/<int:movie_id>/remove-dislike/',
    views.remove_dislike,
    name='remove_dislike'),
]

