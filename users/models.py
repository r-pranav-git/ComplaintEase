'''from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    phone = models.CharField(max_length=20, blank=True, null=True)
    department = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.username'''
from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):

    # This defines the type of account
    ROLE_CHOICES = (
        ('admin', 'Administrator'),
        ('user', 'User'),
    )

    # This field stores whether the user is admin or user
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='user')

    phone = models.CharField(max_length=20, blank=True, null=True)
    department = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.username
