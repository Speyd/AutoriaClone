from accounts.models.user.role import Role
from accounts.models.user.user import User
from accounts.views.profile.profile import get_user
from django.shortcuts import redirect, render, get_object_or_404
from django.db import models
from main.models.location.city import City

def admin_view(request):
    user = get_user(request)
    if not is_admin(request):
        return redirect('accounts:profile')


    return render(request, 'accounts/admin/index.html', {
        'user': user,
        'mode': 'admin',
    })


def is_admin(request):
    user = get_user(request)
    return user and user.role.name == 'admin'