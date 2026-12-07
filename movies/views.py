from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User

from .forms import UserRegistrationForm, MovieForm
from .models import UserProfile, Movie
from .recommender import RecommendationEngine
from django.contrib.auth import authenticate, login, logout


def get_active_profile(request): #returns the loggedin user profil or default guest profile 
    if request.user.is_authenticated:
        user = request.user
    else:
        user, _ = User.objects.get_or_create(username="guest_viewer")

    profile, _ = UserProfile.objects.get_or_create(user=user)
    return profile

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
def user_logout(request):
    logout(request)
    return redirect("home")

def home(request): #for READ displays the movie catalog favorite tags and top 5 matches
    profile = get_active_profile(request)
    movies = Movie.objects.all().order_by("title")

    engine = RecommendationEngine(movies)
    recommendations = engine.get_top_recommendations(profile, limit=5)
    tag_scores = engine.build_tag_scores(profile)
    liked_ids = set(profile.favorite_movies.values_list("id", flat=True))

    context = {
        "movies": movies,
        "recommendations": recommendations,
        "tag_scores": tag_scores,
        "liked_ids": liked_ids,
        "profile": profile,
    }
    return render(request, "movies/home.html", context)

def movie_create(request): #for CREATE add new Movie to the catalog
    if request.method == "POST":
        form = MovieForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = MovieForm()

    return render(request, "movies/movie_form.html", {"form": form, "action": "Add"})

def movie_update(request, pk): #frro UPDATE.. edits an existing movies details & genre tags
    movie = get_object_or_404(Movie, pk=pk)
    if request.method == "POST":
        form = MovieForm(request.POST, instance=movie)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = MovieForm(instance=movie)

    return render(request, "movies/movie_form.html", {"form": form, "action": "Edit"})

def movie_delete(request, pk): #for DELETE removes movie from the catalog
    movie = get_object_or_404(Movie, pk=pk)
    if request.method == "POST":
        movie.delete()
        return redirect("home")

    return render(request, "movies/movie_confirm_delete.html", {"movie": movie})

def toggle_favorite(request, pk): #for UPDATE add or removes movie from the user favorites
    if request.method == "POST":
        profile = get_active_profile(request)
        movie = get_object_or_404(Movie, pk=pk)

        if movie in profile.favorite_movies.all():
            profile.favorite_movies.remove(movie)
        else:
            profile.favorite_movies.add(movie)

    return redirect("home")
