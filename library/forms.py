from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.core.validators import RegexValidator, MaxValueValidator
from .models import Book, Profile, BorrowRequest


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']


class BookForm(forms.ModelForm):
    isbn = forms.CharField(
        validators=[
            RegexValidator(
                regex=r'^(?:\d{10}|\d{13})$',
                message='ISBN must contain 10 or 13 digits.'
            )
        ]
    )

    class Meta:
        model = Book
        fields = [
            'title', 'author', 'isbn', 'edition',
            'copies', 'status', 'description'
        ]

    def clean_edition(self):
        value = self.cleaned_data['edition']
        if value < 1 or value > 100:
            raise forms.ValidationError('Edition must be between 1 and 100.')
        return value

    def clean_copies(self):
        value = self.cleaned_data['copies']
        if value < 1 or value > 100:
            raise forms.ValidationError('Copies must be between 1 and 100.')
        return value


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['avatar']

    def clean_avatar(self):
        image = self.cleaned_data.get('avatar')

        if image:
            if image.size > 2 * 1024 * 1024:
                raise forms.ValidationError('Maximum image size is 2 MB.')

            if not image.name.lower().endswith(('.jpg', '.jpeg', '.png', '.webp')):
                raise forms.ValidationError('Only JPG, JPEG, PNG and WEBP are allowed.')

        return image


class BorrowForm(forms.ModelForm):
    class Meta:
        model = BorrowRequest
        fields = ['message']
        widgets = {
            'message': forms.Textarea(attrs={'placeholder': 'Enter your message'})
        }