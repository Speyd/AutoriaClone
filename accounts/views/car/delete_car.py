from django.shortcuts import redirect, get_object_or_404
from accounts.views.profile.profile import get_user
from main.models.car.car import Car


def delete_profile_car(request, id):
    user = get_user(request)
    if not user:
        return redirect('accounts:login')

    car = get_object_or_404(Car, id=id)

    if car.seller_id != user.id:
        return redirect('accounts:profile')

    car.delete()

    return redirect("accounts:profile_cars")