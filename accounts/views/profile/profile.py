from django.http import JsonResponse
from django.shortcuts import redirect, render
from accounts.models.user.user import User
from main.models.car.car import Car
from main.models.car.car_type.brand import Brand
from main.models.car.car_type.model import Model
from main.models.car.favorite_car import FavoriteCar
from main.models.location.city import City

def get_user(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return None
    try:
        return User.objects.get(id=user_id)
    except User.DoesNotExist:
        return None


def profile_view(request):
    user = get_user(request)
    if not user:
        return redirect('accounts:login')

    cars = Car.objects.filter(seller=user)

    cars_count = cars.count()
    cars_sold = cars.filter(is_sold=True).count()
    cars_favorite = FavoriteCar.objects.filter(user_id=user.id).count()
    cars_purchased = Car.objects.filter(buyer_id=user.id).count()

    return render(request, 'accounts/profile/dashboard/index.html', {
        'user': user,
        'cars_count': cars_count,
        'last_online': user.last_online_at,
        'cars_sold': cars_sold,
        'cars_purchased':  cars_purchased,
        'cars_favorite': cars_favorite,
        'mode': 'profile',
    })

def logout_view(request):
    request.session.flush()
    return redirect('accounts:login')