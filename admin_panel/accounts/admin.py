
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Role

class CustomUserAdmin(UserAdmin):
    model = User
    list_display = ('email', 'username', 'first_name', 'last_name', 'department', 'is_staff')
    search_fields = ('email', 'username', 'first_name', 'last_name')
   
    fieldsets = UserAdmin.fieldsets + (
        (None, {'fields': ('mobile', 'dob', 'roles', 'department')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {'fields': ('mobile', 'dob', 'roles', 'department')}),
    )
    
    class Media:
        js = ["admin_panel/js/auto_reload.js"] 
    

admin.site.register(User, CustomUserAdmin)
admin.site.register(Role)
