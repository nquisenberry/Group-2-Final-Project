from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from .forms import UserRegistrationForm
from .models import UserProfile, Movie
from django.contrib.auth import authenticate, login, logout
from collections import defaultdict
from datetime import date
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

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

    is_favorite = False
    is_disliked = False

    if request.user.is_authenticated:

        profile = request.user.userprofile

        is_favorite = profile.favorite_movies.filter(
            id=movie.id
        ).exists()

        is_disliked = profile.disliked_movies.filter(
            id=movie.id
        ).exists()

    return render(
        request,
        "movies/movie_detail.html",
        {
            "movie": movie,
            "is_favorite": is_favorite,
            "is_disliked": is_disliked,
        }
    )

@login_required
@require_POST
def add_favorite(request, movie_id):

    movie = get_object_or_404(Movie, id=movie_id)

    profile = request.user.userprofile

    # Remove from dislikes if already disliked
    profile.disliked_movies.remove(movie)

    # Add to favorites
    profile.favorite_movies.add(movie)

    return redirect(
        "movie_detail",
        movie_id=movie.id
    )

@login_required
@require_POST
def add_dislike(request, movie_id):

    movie = get_object_or_404(Movie, id=movie_id)

    profile = request.user.userprofile

    # Remove from favorites if already favorited
    profile.favorite_movies.remove(movie)

    # Add to dislikes
    profile.disliked_movies.add(movie)

    return redirect(
        "movie_detail",
        movie_id=movie.id
    )

@login_required
def profile(request):

    profile = request.user.userprofile
 
    return render(
        request,
        "movies/profile.html",
        {"profile": profile}
    )

@login_required
def recommendations(request):

    profile = request.user.userprofile

    today = date.today()

    age = (
        today.year
        - profile.date_of_birth.year
    )

    if (
        (today.month, today.day)
        <
        (
            profile.date_of_birth.month,
            profile.date_of_birth.day
        )
    ):
        age -= 1

    genre_scores = defaultdict(int)

    # Favorites = +1
    for movie in profile.favorite_movies.all():

        genres = movie.genres.split(",")

        for genre in genres:

            genre = genre.strip()

            genre_scores[genre] += 2

            if genre_scores[genre] > 10:
                genre_scores[genre] = 10

    # Dislikes = -1
    for movie in profile.disliked_movies.all():

        genres = movie.genres.split(",")

        for genre in genres:

            genre = genre.strip()

            genre_scores[genre] -= 1

            if genre_scores[genre] < -10:
                genre_scores[genre] = -10

    recommendations = []

    for movie in Movie.objects.all():

                # Age filtering

        if age < 13:

            if movie.mpaa_rating not in [
                "G",
                "PG"
            ]:
                continue

        elif age < 17:

            if movie.mpaa_rating not in [
                "G",
                "PG",
                "PG-13"
            ]:
                continue

        elif age < 18:

            if movie.mpaa_rating not in [
                "G",
                "PG",
                "PG-13",
                "R"
            ]:
                continue

        # skip already rated movies
        if movie in profile.favorite_movies.all():
            continue

        if movie in profile.disliked_movies.all():
            continue

        score = 0

        genres = movie.genres.split(",")

        for genre in genres:

            genre = genre.strip()

            score += genre_scores.get(genre, 0)

        if score > 0:
            recommendations.append((movie, score))

    recommendations.sort(
        key=lambda item: item[1],
        reverse=True
    )

    return render(
    request,
    "movies/recommendations.html",
    {
        "age": age,
        "genre_scores": dict(genre_scores),
        "recommendations": recommendations[:5]
    }
)


def user_logout(request):

    logout(request)

    return redirect("home")


# Remove Movie from Favorites

@login_required
@require_POST
def remove_favorite(request, movie_id):

    movie = get_object_or_404(Movie, id=movie_id)

    profile = request.user.userprofile

    # Remove movie from favorites
    profile.favorite_movies.remove(movie)

    return redirect(
        "movie_detail",
        movie_id=movie.id
    )


# Remove Movie from Dislikes

@login_required
@require_POST
def remove_dislike(request, movie_id):

    movie = get_object_or_404(Movie, id=movie_id)

    profile = request.user.userprofile

    # Remove movie from dislikes
    profile.disliked_movies.remove(movie)

    return redirect(
        "movie_detail",
        movie_id=movie.id
    )
