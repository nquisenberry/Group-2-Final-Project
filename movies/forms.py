from django import forms
from django.contrib.auth.models import User
from .models import Movie


class UserRegistrationForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput
    )

    confirm_password = forms.CharField(
        widget=forms.PasswordInput
    )

    date_of_birth = forms.DateField(
        widget=forms.DateInput(
            attrs={"type": "date"}
        )
    )

    class Meta:
        model = User
        fields = [
            "username",
            "password"
        ]

    def clean(self):
        cleaned_data = super().clean()

        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get(
            "confirm_password"
        )

        if password != confirm_password:
            raise forms.ValidationError(
                "Passwords do not match."
            )

        return cleaned_data
    
class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = [
            "title",
            "release_year",
            "runtime",
            "genres",
            "mpaa_rating",
            "description",
        ]
        widgets = {
            "genres": forms.TextInput(
                attrs={"placeholder": "e.g., Sci-Fi, Action, Thriller"}
            ),
            "description": forms.Textarea(attrs={"rows": 3}),
        }