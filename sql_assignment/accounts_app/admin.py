from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth import get_user_model
from .models import Profile, Professor 

Profile = get_user_model()

@admin.register(Profile)
class CustomProfileAdmin(UserAdmin):
    model = Profile
    fieldsets = UserAdmin.fieldsets + (
        ("Extra", {"fields": ("role", "org", "cognito_id", "is_resigned")}),
    )

@admin.register(Professor)
class ProfessorAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'primary_email', 'org')
    search_fields = ('first_name', 'last_name', 'primary_email')
    list_filter = ('org',)
