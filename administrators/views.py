# administrators/views.py
from django.shortcuts import render
from users.decorators import admin_required

@admin_required()          # <- only allows users with role == 'admin'
def dashboard_view(request):
    return render(request, 'administrators/dashboard.html')
