from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User


class StudentProfile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    university = models.ForeignKey(
        'repository.University',
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    department = models.CharField(max_length=100)
    level = models.CharField(max_length=20)

    def __str__(self):
        return self.user.username