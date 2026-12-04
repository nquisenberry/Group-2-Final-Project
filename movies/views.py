from django.shortcuts import render, redirect
from django.contrib.auth.models import User

from .forms import UserRegistrationForm
from .models import UserProfile, Movie

from django.contrib.auth import authenticate, login


def register(request):

    if request.method == "POST":
        form = UserRegistrationForm(request.POST)

        if form.is_valid():

            user = User.objects.create_user(
                username=form.cleaned_data["username"],
                password=form.cleaned_data["password"]
            )

            UserProfile.objects.create(
                user=user,
                date_of_birth=form.cleaned_data[
                    "date_of_birth"
                ]
            )

            return redirect("login")

    else:
        form = UserRegistrationForm()

    return render(
        request,
        "movies/register.html",
        {"form": form}
    )

def user_login(request):

    message = ""

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)

            if user.is_staff:
                return redirect("/admin")

            return redirect("home")

        else:
            message = "Invalid username or password."

    return render(
        request,
        "movies/login.html",
        {"message": message}
    )

def home(request):
    return render(
        request,
        "movies/home.html"
    )

def movie_list(request):
    movies = Movie.objects.all()

    return render(
        request,
        "movies/movie_list.html",
        {"movies": movies}
    )

def movie_detail(request, movie_id):
    movie = Movie.objects.get(id=movie_id)

    return render(
        request,
        "movies/movie_detail.html",
        {"movie": movie}
    )

def add_favorite(request, movie_id):

    movie = Movie.objects.get(id=movie_id)

    profile = request.user.userprofile

    profile.favorite_movies.add(movie)

    return redirect(
        "movie_detail",
        movie_id=movie.id
    )

def profile(request):

    profile = request.user.userprofile

    return render(
        request,
        "movies/profile.html",
        {"profile": profile}
    )

def add_dislike(request, movie_id):

    movie = Movie.objects.get(id=movie_id)

    profile = request.user.userprofile

    profile.disliked_movies.add(movie)

    return redirect(
        "movie_detail",
        movie_id=movie.id
    )
