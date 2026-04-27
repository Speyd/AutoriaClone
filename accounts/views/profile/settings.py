import cloudinary.uploader

from django.shortcuts import redirect, render
from accounts.views.profile.profile import get_user
from main.models.location.city import City
from accounts.models.user.user import User


def settings_view(request):
    user = get_user(request)
    if not user:
        return redirect('accounts:login')

    if request.method == "POST":
        phone = request.POST.get('phone')

        if User.objects.filter(phone=phone).exclude(id=user.id).exists():
            return render(request, 'accounts/profile/settings.html', {
                'user': user,
                'cities': [],
                'error': 'Цей номер вже використовується'
            })

        user.name = request.POST.get('name')
        user.surname = request.POST.get('surname')
        user.phone = phone

        city_id = request.POST.get('city')
        if city_id:
            user.city_id = city_id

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
        return redirect('accounts:profile_settings')

    return render(request, 'accounts/profile/settings.html', {
        'user': user,
        'cities': [],
    })