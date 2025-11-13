from django.http import HttpResponse

def home(request):
    return HttpResponse("<h1>Welcome to ComplaintEase</h1><p>Go to <a href='/users/register/'>Register</a></p>")
