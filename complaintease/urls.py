from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.home, name='home'),   # 👈 add this for homepage
    path('admin/', admin.site.urls),
    path('users/', include('users.urls')),

]
