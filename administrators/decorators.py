from django.shortcuts import redirect
from django.contrib import messages

def admin_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect("users:login")

        if request.user.role != "admin":
            messages.error(request, "You do not have permission to access this page.")
            return redirect("users:profile")

        return view_func(request, *args, **kwargs)
    return wrapper
