from django.urls import path
from . import views

app_name = "administrators"

urlpatterns = [
    path("dashboard/", views.dashboard, name="dashboard"),
    path("complaints/", views.all_complaints, name="all_complaints"),
    path("sentiments/", views.sentiments, name="sentiments"),
    path("analytics/", views.analytics, name="analytics"),
    path("users/", views.manage_users, name="manage_users"),
]
