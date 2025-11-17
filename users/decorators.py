from django.shortcuts import redirect
from functools import wraps

def admin_required(redirect_to="users:login"):
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped(request, *args, **kwargs):
            user = request.user
            if not user.is_authenticated:
                return redirect(redirect_to)
            if getattr(user, "role", "").lower() != "admin":
                return redirect(redirect_to)
            return view_func(request, *args, **kwargs)
        return _wrapped
    return decorator
