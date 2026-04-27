import cloudinary
from django.http import JsonResponse

from accounts.models.user.role import Role
from accounts.models.user.user import User
from accounts.views.admin.admin import is_admin
from django.shortcuts import redirect, render, get_object_or_404
from django.db import models
from accounts.views.profile.profile import get_user
from main.models.location.city import City
from main.models.location.region import Region

def users_view(request):
    if not is_admin(request):
        return redirect('accounts:profile')
    
    user = get_user(request)
    
    users = User.objects.all().select_related('city', 'role').order_by('-id')

    search = request.GET.get('search')
    if search:
        users = users.filter(
            models.Q(name__icontains=search) |
            models.Q(email__icontains=search) |
            models.Q(phone__icontains=search)
        )
    region_id = request.GET.get('region')
    if region_id:
        users = users.filter(city__region_id=region_id)

    regions = Region.objects.all()

    return render(request, 'accounts/admin/users/index.html', {
        'user': user,
        'users': users,
        'regions': regions
    })


def load_more_users(request):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    offset = int(request.GET.get('offset', 0))
    load = int(request.GET.get('load', 6))
    search = request.GET.get('search')
    region_id = request.GET.get('region')

    qs = User.objects.all().select_related('city', 'role').order_by('-id')

    if search:
        qs = qs.filter(
            models.Q(name__icontains=search) |
            models.Q(email__icontains=search) |
            models.Q(phone__icontains=search)
        )

    if region_id:
        qs = qs.filter(city__region_id=region_id)


    users = qs[offset:offset + load]
    data = [user_to_dict(c) for c in users]

    return JsonResponse({'users': data})


def user_to_dict(u):
    return {
        'id': u.id,
        'image': u.image,
        'name': u.name,
        'surname': u.surname,
        'email': u.email,
        'phone': u.phone if u.phone else 'Номер не вказано',
        'city': u.city.name if u.city else 'Місто не вказано',
        'region': u.city.region.name if u.city else 'Регіон не вказано',
        'is_online': u.is_online,
    }

def user_edit(request, user_id):
    if not is_admin(request):
        return redirect('accounts:profile')

    
    user = get_object_or_404(User, id=user_id)

    if request.method == "POST":
        phone = request.POST.get('phone')

        if User.objects.filter(phone=phone).exclude(id=user.id).exists():
            return render(request, 'accounts/admin/users/edit.html', {
                'user': user,
                'regions': Region.objects.all(),
                'roles': Role.objects.all(),
                'error': 'Цей номер вже використовується'
            })

        user.name = request.POST.get('name')
        user.surname = request.POST.get('surname')
        user.phone = phone

        city_id = request.POST.get('city')
        if city_id:
            user.city_id = city_id

        role_id = request.POST.get('role')
        if role_id:
            user.role_id = role_id

        image_file = request.FILES.get("image")
        if image_file:
            result = cloudinary.uploader.upload(
                image_file,
                folder="profile_avatars",
                public_id=f"user_{user.id}_avatar",
                overwrite=True
            )
            user.image = result["secure_url"]

        user.save()

        return redirect('accounts:admin_users')
    
    regions = Region.objects.all()
    roles = Role.objects.all()


    return render(request, 'accounts/admin/users/edit.html', {
        'user': user,
        'regions': regions,
        'roles': roles,
    })