from django.http import JsonResponse
from django.shortcuts import redirect, render, get_object_or_404
from accounts.views.admin.admin import is_admin
from accounts.views.profile.profile import get_user
from main.models.car.car import Car
from main.models.car.favorite_car import FavoriteCar

def favorite_cars_view(request):
    user = get_user(request)
    if not user:
        return redirect('accounts:profile')

    return render(request, 'accounts/profile/favorite_car.html', {
        'user': user,
    })


def load_more_favorite_cars(request):
    user = get_user(request)
    if not user:
        return redirect('accounts:profile')

    offset = int(request.GET.get('offset', 0))
    load = int(request.GET.get('load', 6))

    qs = FavoriteCar.objects.filter(user_id=user.id).all()

    favorite_cars = qs[offset:offset + load]
    data = [favorite_car_to_dict(c) for c in favorite_cars]

    return JsonResponse({'cars': data})

def favorite_car_to_dict(c):
    return {
        'id': c.id,
        'model': c.car.model.name if c.car.model else "Невідома модель",
        'brand': c.car.model.brand.name if c.car.model.brand else "Невідомий бренд",
        'year': c.car.year,
        'price': c.car.price,
        'fuel': c.car.fuel.name if c.car.fuel else "Невідоме пальне",
        'transmission': c.car.transmission.name if c.car.transmission else "Невідома коробка передачь",
        'region': c.car.city.region.name if (c.car.city and c.car.city.region) else "Невідомий регіон",
        'image': c.car.image,
        'mileage': c.car.mileage,
        'seller_name': c.car.seller.name,
        'seller_surname': c.car.seller.surname,
    }

def create_favorite_car_view(request, id):
    user = get_user(request)
    if not user:
        return redirect('accounts:profile')

    car = get_object_or_404(Car, id=id)
    if car:
        FavoriteCar.objects.create(
            car_id=car.id,
            user_id=user.id,
        )

        next_url = request.POST.get('next')
        if next_url:
            return redirect(next_url)

        return redirect('accounts:admin_favorite_cars')
    
    
    return render(request, 'accounts/admin/favorite_car.html', {
        'user': user,
    })


def toggle_favorite_car(request, id):
    user = get_user(request)

    if not user:
        return JsonResponse({'error': 'unauthorized'}, status=401)

    favorite, created = FavoriteCar.objects.get_or_create(
        user=user,
        car_id=id
    )

    if not created:
        favorite.delete()
        return JsonResponse({'status': 'removed'})

    return JsonResponse({'status': 'added'})

def delete_favorite_car_view(request, id):
    user = get_user(request)
    if not user:
        return redirect('accounts:profile')

    favorite_car = get_object_or_404(FavoriteCar, id=id)
    if favorite_car.user_id != user.id or not is_admin(request):
        redirect("accounts:profile_favorite_cars")

    favorite_car.delete()

    return redirect("accounts:profile_favorite_cars")