import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "cinematch_project.settings")
django.setup()

from movies.models import Movie

STARTER_MOVIES = [
    {
        "title": "Inception",
        "release_year": 2010,
        "runtime": 148,
        "genres": "Sci-Fi, Action, Thriller",
        "mpaa_rating": "PG-13",
        "description": "A skilled thief enters people's dreams to plant an idea inside a target's subconscious.",
    },
    {
        "title": "The Matrix",
        "release_year": 1999,
        "runtime": 136,
        "genres": "Sci-Fi, Action",
        "mpaa_rating": "R",
        "description": "A hacker discovers reality is a computer simulation and joins a rebellion to free humanity.",
    },
    {
        "title": "Interstellar",
        "release_year": 2014,
        "runtime": 169,
        "genres": "Sci-Fi, Drama, Adventure",
        "mpaa_rating": "PG-13",
        "description": "Explorers travel through a wormhole in space in an attempt to ensure humanity's survival.",
    },
    {
        "title": "The Dark Knight",
        "release_year": 2008,
        "runtime": 152,
        "genres": "Action, Thriller, Drama",
        "mpaa_rating": "PG-13",
        "description": "Batman faces the Joker, a criminal mastermind determined to plunge Gotham City into chaos.",
    },
    {
        "title": "Arrival",
        "release_year": 2016,
        "runtime": 116,
        "genres": "Sci-Fi, Drama, Mystery",
        "mpaa_rating": "PG-13",
        "description": "A linguist works with the military to communicate with alien lifeforms after spacecraft land on Earth.",
    },
    {
        "title": "Knives Out",
        "release_year": 2019,
        "runtime": 130,
        "genres": "Mystery, Comedy, Thriller",
        "mpaa_rating": "PG-13",
        "description": "A sharp detective investigates the sudden death of a wealthy crime novelist surrounded by his eccentric family.",
    },
    {
        "title": "Spider-Man: Into the Spider-Verse",
        "release_year": 2018,
        "runtime": 117,
        "genres": "Animation, Action, Adventure",
        "mpaa_rating": "PG",
        "description": "Teenager Miles Morales teams up with heroes from alternate dimensions to stop a multiverse threat.",
    },
    {
        "title": "Toy Story",
        "release_year": 1995,
        "runtime": 81,
        "genres": "Animation, Comedy, Adventure",
        "mpaa_rating": "G",
        "description": "A cowboy doll feels threatened when a flashy new space ranger toy arrives in his kid's bedroom.",
    },
    {
        "title": "Superbad",
        "release_year": 2007,
        "runtime": 113,
        "genres": "Comedy",
        "mpaa_rating": "R",
        "description": "Two inseparable high school seniors try to make their last weekend before college unforgettable.",
    },
    {
        "title": "La La Land",
        "release_year": 2016,
        "runtime": 128,
        "genres": "Romance, Drama, Comedy",
        "mpaa_rating": "PG-13",
        "description": "An aspiring actress and a jazz musician fall in love while chasing their dreams in Los Angeles.",
    },
    {
        "title": "Pride & Prejudice",
        "release_year": 2005,
        "runtime": 129,
        "genres": "Romance, Drama",
        "mpaa_rating": "PG",
        "description": "Sparks fly when spirited Elizabeth Bennet meets the proud and wealthy Mr. Darcy.",
    },
    {
        "title": "Get Out",
        "release_year": 2017,
        "runtime": 104,
        "genres": "Horror, Thriller, Mystery",
        "mpaa_rating": "R",
        "description": "A young photographer uncovers a disturbing secret when he meets his girlfriend's family for the weekend.",
    },
    {
        "title": "A Quiet Place",
        "release_year": 2018,
        "runtime": 90,
        "genres": "Horror, Sci-Fi, Thriller",
        "mpaa_rating": "PG-13",
        "description": "A family must live in complete silence to hide from blind creatures that hunt by sound.",
    },
    {
        "title": "Dune",
        "release_year": 2021,
        "runtime": 155,
        "genres": "Sci-Fi, Adventure, Action",
        "mpaa_rating": "PG-13",
        "description": "A gifted young noble must travel to the most dangerous desert planet in the universe to protect his people.",
    },
    {
        "title": "The Grand Budapest Hotel",
        "release_year": 2014,
        "runtime": 99,
        "genres": "Comedy, Adventure, Mystery",
        "mpaa_rating": "R",
        "description": "A legendary hotel concierge and his lobby boy get tangled up in the theft of a priceless painting.",
    },
]

added = 0
for item in STARTER_MOVIES:
    _, created = Movie.objects.get_or_create(
        title=item["title"],
        defaults={
            "release_year": item["release_year"],
            "runtime": item["runtime"],
            "genres": item["genres"],
            "mpaa_rating": item["mpaa_rating"],
            "description": item["description"],
        },
    )
    if created:
        added += 1

print(f"Added {added} new movies.. Total in database: {Movie.objects.count()}")