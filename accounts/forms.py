
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

from .models import StudentProfile
from repository.models import University


class StudentRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    university = forms.ModelChoiceField(
        queryset=University.objects.all(),
        required=False
    )

    department = forms.CharField(max_length=100)

    LEVEL_CHOICES = [
        ('100', '100 Level'),
        ('200', '200 Level'),
        ('300', '300 Level'),
        ('400', '400 Level'),
        ('500', '500 Level'),
    ]

    level = forms.ChoiceField(choices=LEVEL_CHOICES)

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'password1',
            'password2',
        ]

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']

        if commit:
            user.save()

            StudentProfile.objects.create(
                user=user,
                university=self.cleaned_data['university'],
                department=self.cleaned_data['department'],
                level=self.cleaned_data['level'],
            )

        return user