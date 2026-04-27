from django.http import JsonResponse
from django.shortcuts import redirect, render
from accounts.views.profile.profile import get_user
from main.models.car.car import Car

def purchased_cars_view(request):
    user = get_user(request)
    if not user:
        return redirect('accounts:profile')

    return render(request, 'accounts/profile/purchased_car.html', {
        'user': user,
    })


def load_more_purchased_cars(request):
    user = get_user(request)
    if not user:
        return redirect('accounts:profile')

    offset = int(request.GET.get('offset', 0))
    load = int(request.GET.get('load', 6))

    qs = Car.objects.filter(buyer_id=user.id)
    purchased_cars = qs[offset:offset + load]
    data = [purchased_car_to_dict(c) for c in purchased_cars]

    return JsonResponse({'cars': data})

def purchased_car_to_dict(c):
    return {
        'id': c.id,
        'model': c.model.name if c.model else "Невідома модель",
        'brand': c.model.brand.name if c.model.brand else "Невідомий бренд",
        'year': c.year,
        'price': c.price,
        'fuel': c.fuel.name if c.fuel else "Невідоме пальне",
        'transmission': c.transmission.name if c.transmission else "Невідома коробка передачь",
        'region': c.city.region.name if (c.city and c.city.region) else "Невідомий регіон",
        'image': c.image,
        'mileage': c.mileage,
        'seller_name': c.seller.name,
        'seller_surname': c.seller.surname,
    }