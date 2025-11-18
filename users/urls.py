from django.urls import path
from . import views

app_name = "users"

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile_view, name='profile'),
    path("complaint/add/", views.add_complaint, name="add_complaint"),
    path("history/", views.history, name="history"),
    path("complaint/update/<int:id>/", views.update_complaint, name="update_complaint"),
    path("complaint/delete/<int:id>/", views.delete_complaint, name="delete_complaint"),
]

