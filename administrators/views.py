from django.shortcuts import render
from users.models import Complaint
from .decorators import admin_required
from users.models import User

@admin_required
def dashboard(request):
    total = Complaint.objects.count()
    seen = Complaint.objects.filter(status="seen").count()
    unseen = Complaint.objects.filter(status="unseen").count()

    return render(request, "administrators/dashboard.html", {
        "total": total,
        "seen": seen,
        "unseen": unseen
    })

@admin_required
def all_complaints(request):
    complaints = Complaint.objects.all().order_by("-created_at")
    return render(request, "administrators/all_complaints.html", {"complaints": complaints})

@admin_required
def sentiments(request):
    positive = Complaint.objects.filter(sentiment="positive").count()
    neutral = Complaint.objects.filter(sentiment="neutral").count()
    negative = Complaint.objects.filter(sentiment="negative").count()

    return render(request, "administrators/sentiments.html", {
        "positive": positive,
        "neutral": neutral,
        "negative": negative
    })

@admin_required
def analytics(request):
    positive = Complaint.objects.filter(sentiment="positive").count()
    neutral = Complaint.objects.filter(sentiment="neutral").count()
    negative = Complaint.objects.filter(sentiment="negative").count()

    return render(request, "administrators/analytics.html", {
        "positive": positive,
        "neutral": neutral,
        "negative": negative
    })



@admin_required
def manage_users(request):
    users = User.objects.all()
    return render(request, "administrators/manage_users.html", {"users": users})

