
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.conf import settings

class Complaint(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    subject = models.CharField(max_length=200)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    # status: Workflow status
    status = models.CharField(
        max_length=20,
        choices=[("Pending", "Pending"), ("In Progress", "In Progress"), ("Resolved", "Resolved")],
        default="Pending"
    )
    sentiment = models.CharField(
        max_length=20,
        choices=[("positive", "Positive"), ("neutral", "Neutral"), ("negative", "Negative")],
        default="neutral"
    )

    # allow edit/delete for 10 minutes
    editable_until = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.subject} ({self.user.username})"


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
    college = models.CharField(max_length=150, blank=True, null=True)
    



    def __str__(self):
        return self.username
