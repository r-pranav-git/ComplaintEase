from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from users.decorators import admin_required  # if you created it
from datetime import datetime, timedelta

def home(request):
    """
    Simple site homepage. Shows links to login / admin.
    """
    return render(request, "home.html")


@admin_required()
def dashboard_view(request):
    # Sample KPI numbers (replace with real ORM queries)
    users_count = 1245
    users_active = 987
    open_complaints = 42
    new_this_month = 15
    resolved_complaints = 320
    resolved_this_month = 26
    sla_breaches = 3
    sla_last7 = 1

    # Sample monthly data (last 6 months)
    monthly_labels = ["Jun","Jul","Aug","Sep","Oct","Nov"]
    monthly_counts = [30, 45, 40, 55, 60, 42]

    # Sample categories
    category_labels = ["Billing","Service","Technical","Delivery","Other"]
    category_counts = [12, 15, 8, 4, 3]

    # Recent complaints list (dicts) — replace with actual queryset values
    recent_complaints = [
        {"id": 1001, "user": "bob", "category": "Service", "status": "Open", "created": "2025-11-10"},
        {"id": 1005, "user": "rita", "category": "Billing", "status": "Resolved", "created": "2025-11-08"},
        {"id": 1007, "user": "sam", "category": "Technical", "status": "Open", "created": "2025-11-06"},
    ]

    context = {
        "users_count": users_count,
        "users_active": users_active,
        "open_complaints": open_complaints,
        "new_this_month": new_this_month,
        "resolved_complaints": resolved_complaints,
        "resolved_this_month": resolved_this_month,
        "sla_breaches": sla_breaches,
        "sla_last7": sla_last7,
        "monthly_labels": monthly_labels,
        "monthly_counts": monthly_counts,
        "category_labels": category_labels,
        "category_counts": category_counts,
        "recent_complaints": recent_complaints,
    }
    return render(request, "administrators/dashboard.html", context)
