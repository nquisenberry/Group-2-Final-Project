from django.db import models
from django.contrib.auth.models import User

RATING_CHOICES = [
    ('G', 'G'),
    ('PG', 'PG'),
    ('PG-13', 'PG-13'),
    ('R', 'R'),
    ('NC-17', 'NC-17'),
]

class Movie(models.Model):
    cover = models.ImageField(
    upload_to='covers/',
    blank=True,
    null=True
    )
    title = models.CharField(max_length=100)
    release_year = models.IntegerField()
    runtime = models.IntegerField()
    genres = models.CharField(max_length=100)
    mpaa_rating = models.CharField(max_length=10,
    choices=RATING_CHOICES
    )
    description = models.TextField()

    justwatch_url = models.URLField(
    max_length=500,
    blank=True
)

    def __str__(self):
        return self.title


class UserProfile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    date_of_birth = models.DateField(
        null=True,
        blank=True
    )

    favorite_movies = models.ManyToManyField(
        Movie,
        related_name="favorites",
        blank=True
    )

    disliked_movies = models.ManyToManyField(
        Movie,
        related_name="dislikes",
        blank=True
    )

    def __str__(self):
        return self.user.username
