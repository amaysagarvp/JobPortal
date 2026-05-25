from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'role', 'mobile', 'is_approved', 'is_active')
    list_filter = ('role', 'is_approved', 'is_active')
    search_fields = ('username', 'email', 'mobile')
    fieldsets = UserAdmin.fieldsets + (
        ('Extra Fields', {'fields': ('role', 'mobile', 'profile_photo', 'location', 
                                     'is_approved', 'skill_category', 'hourly_rate', 
                                     'experience_years', 'company_name')}),
    )

admin.site.register(User, CustomUserAdmin)