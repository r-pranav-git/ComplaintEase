from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    model = User

    fieldsets = UserAdmin.fieldsets + (
        ('Extra', {'fields': ('phone', 'department', 'role')}),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Extra', {'fields': ('phone', 'department', 'role')}),
    )

    list_display = ("username", "email", "role", "is_staff")
