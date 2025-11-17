from django.urls import path
from . import views

app_name = 'administrators'

urlpatterns = [
    path('dashboard/', views.dashboard_view, name='dashboard'),
]
