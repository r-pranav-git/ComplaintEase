from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from .forms import UserRegisterForm
from .forms import LoginForm
from django.http import HttpResponse

User = get_user_model()  # custom user model


# ------------------- REGISTER VIEW -------------------
def register_view(request):
    if request.method == "POST":
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully! You can now log in.")
            return redirect('users:login')  # FIXED (namespaced)
    else:
        form = UserRegisterForm()
    return render(request, 'users/register.html', {'form': form})


# ------------------- LOGIN VIEW (UPDATED) -------------------

def login_view(request):
    form = LoginForm(request.POST or None)

    # show GET to confirm view is used
    if request.method == "GET":
        # debug message visible in server logs
        print("DEBUG: GET /users/login/ view used")

    if request.method == "POST":
        print("DEBUG: POST received:", request.POST)
        if form.is_valid():
            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")
            print("DEBUG: form valid — username:", username)
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                role = getattr(user, "role", "") or ""
                
                # redirect based on role
                if role.lower() == "admin":
                    print("DEBUG: redirecting to admin dashboard")
                    return redirect("administrators:dashboard")
                print("DEBUG: redirecting to user page")
                return redirect("users:page")
            else:
                messages.error(request, "Invalid username or password")
                print("DEBUG: authenticate returned None")
        else:
            messages.error(request, "Form invalid")
            print("DEBUG: form errors:", form.errors)

    return render(request, "users/login.html", {"form": form})

# ------------------- LOGOUT VIEW -------------------
def logout_view(request):
    logout(request)
    return redirect('users:login')


# ------------------- PROFILE VIEW -------------------
@login_required
def profile_view(request):
    return render(request, 'users/profile.html', {'user': request.user})

@login_required
def page_view(request):
    return render(request, 'users/page.html')

