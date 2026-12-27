from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.db.models import ProtectedError
from django.shortcuts import get_object_or_404, redirect, render

from .models import Department, Region, TradePoint, User


def is_admin(user):
    return user.is_superuser or user.role == User.ROLE_ADMIN


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('dashboard')
    else:
        form = AuthenticationForm(request)

    form.fields['username'].label = 'Логін'
    form.fields['password'].label = 'Пароль'
    return render(request, 'main/login.html', {'form': form})


@login_required
def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def dashboard_view(request):
    return redirect('admin_panel' if is_admin(request.user) else 'user_panel')


@login_required
def admin_panel_view(request):
    if not is_admin(request.user):
        return redirect('user_panel')

    context = {
        'roles': User.ROLE_CHOICES,
        'users': User.objects.all().order_by('id'),
        'regions': Region.objects.all().order_by('name'),
        'departments': Department.objects.select_related('parent').order_by('id'),
        'points': TradePoint.objects.select_related('region', 'department').order_by('code'),
        'error': request.session.pop('admin_error', None),
    }
    return render(request, 'main/admin_panel.html', context)


@login_required
def delete_region_view(request, pk):
    if not is_admin(request.user) or request.method != 'POST':
        return redirect('dashboard')
    region = get_object_or_404(Region, pk=pk)
    try:
        region.delete()
    except ProtectedError:
        request.session['admin_error'] = 'Неможливо видалити регіон: існують пов’язані об’єкти.'
    return redirect('admin_panel')


@login_required
def delete_department_view(request, pk):
    if not is_admin(request.user) or request.method != 'POST':
        return redirect('dashboard')
    department = get_object_or_404(Department, pk=pk)
    try:
        department.delete()
    except ProtectedError:
        request.session['admin_error'] = 'Неможливо видалити підрозділ: є дочірні елементи або об’єкти.'
    return redirect('admin_panel')


@login_required
def user_panel_view(request):
    region_id = request.GET.get('region')
    regions = Region.objects.all().order_by('name')
    points = TradePoint.objects.filter(is_active=True).select_related('region', 'department')
    if region_id:
        points = points.filter(region_id=region_id)

    return render(
        request,
        'main/user_panel.html',
        {'regions': regions, 'points': points, 'selected_region': region_id},
    )