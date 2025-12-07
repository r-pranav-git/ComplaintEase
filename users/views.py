from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from .forms import UserRegisterForm
from .forms import LoginForm
from django.http import HttpResponse
from django.utils import timezone
from datetime import timedelta
from .models import Complaint
from .forms import ComplaintForm
from textblob import TextBlob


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

    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")

            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                role = getattr(user, "role", "") or ""

                print("ROLE CHECK:", role)  # debug

                if role.lower() in ["admin", "administrator"]:
                    return redirect("administrators:dashboard")

                return redirect("users:profile")
            else:
                messages.error(request, "Invalid username or password")
        else:
            messages.error(request, "Form invalid")
    else:
        form = LoginForm()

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
def add_complaint(request):
    if request.method == "POST":
        form = ComplaintForm(request.POST)
        if form.is_valid():
            complaint = form.save(commit=False)
            complaint.user = request.user
            
            # ****** SENTIMENT ANALYSIS *******
            text = complaint.description
            blob = TextBlob(text)
            polarity = blob.sentiment.polarity  # -1 to +1

            if polarity > 0:
                complaint.sentiment = "positive"
            elif polarity < 0:
                complaint.sentiment = "negative"
            else:
                complaint.sentiment = "neutral"
            # ***********************************

            complaint.editable_until = timezone.now() + timedelta(minutes=10)
            complaint.save()
            return redirect("users:history")
    else:
        form = ComplaintForm()

    return render(request, "users/add_complaint.html", {"form": form})




@login_required
def history(request):
    complaints = Complaint.objects.select_related('user').filter(user=request.user).order_by("-created_at")
    now = timezone.now()
    return render(request, "users/history.html", {"complaints": complaints, "now": now})

@login_required
def update_complaint(request, id):
    complaint = Complaint.objects.get(id=id, user=request.user)

    if timezone.now() > complaint.editable_until:
        messages.error(request, "You cannot edit this complaint anymore.")
        return redirect("users:history")

    if request.method == "POST":
        form = ComplaintForm(request.POST, instance=complaint)
        if form.is_valid():
            form.save()
            return redirect("users:history")
    else:
        form = ComplaintForm(instance=complaint)

    return render(request, "users/update_complaint.html", {"form": form})

@login_required
def delete_complaint(request, id):
    complaint = Complaint.objects.get(id=id, user=request.user)

    if timezone.now() > complaint.editable_until:
        messages.error(request, "You cannot delete this complaint anymore.")
        return redirect("users:history")

    complaint.delete()
    return redirect("users:history")


