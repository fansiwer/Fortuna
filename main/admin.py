from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Region, Department, TradePoint


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Роль у системі', {'fields': ('role',)}),
    )
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ('Роль у системі', {'fields': ('role',)}),
    )
    list_display = ('username', 'role', 'is_active', 'is_staff', 'is_superuser')
    list_filter = ('role', 'is_active')


@admin.register(Region)
class RegionAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'parent')
    list_filter = ('parent',)
    search_fields = ('name',)


@admin.register(TradePoint)
class TradePointAdmin(admin.ModelAdmin):
    list_display = (
        "code",
        "department",
        "region",
        "address",
        "mall",
        "is_active",
        "latitude",
        "longitude",
    )
    list_filter = ("region", "department", "is_active")
    search_fields = ("code", "address", "mall")