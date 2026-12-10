from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User
@admin.register(User)
class SeedUserAdmin(UserAdmin):
    fieldsets=UserAdmin.fieldsets + (('Профиль обмена',{'fields':('city','about')}),)
    add_fieldsets=UserAdmin.add_fieldsets
