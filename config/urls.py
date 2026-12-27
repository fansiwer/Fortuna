from django.contrib import admin
from django.urls import path
from main import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.dashboard_view, name='dashboard'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('panel/admin/', views.admin_panel_view, name='admin_panel'),
    path('panel/admin/regions/<int:pk>/delete/', views.delete_region_view, name='delete_region'),
    path('panel/admin/departments/<int:pk>/delete/', views.delete_department_view, name='delete_department'),
    path('panel/user/', views.user_panel_view, name='user_panel'),
]