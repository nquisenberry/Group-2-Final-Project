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
        "add/", 
        views.movie_create, 
        name="movie_create"
    ),
    path(
        "edit/<int:pk>/",
        views.movie_update, 
        name="movie_update"
    ),
    path(
        "delete/<int:pk>/",
        views.movie_delete, 
        name="movie_delete"
    ),
    path(
        "favorite/<int:pk>/",
        views.toggle_favorite,
        name="toggle_favorite"
    ),
    path(
        "logout/",
        views.user_logout,
        name="logout"
    ),
]