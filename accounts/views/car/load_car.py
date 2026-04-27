from django.http import JsonResponse
from django.shortcuts import redirect, render
from accounts.views.admin.admin import is_admin
from accounts.views.profile.profile import get_user
from main.models.car.car import Car
from main.models.car.car_options.fuel import Fuel
from main.models.car.car_options.transmission import Transmission
from main.models.car.car_type.brand import Brand
from main.models.location.region import Region
from main.views.cars import get_cars_queryset


def profile_cars_view(request):
    user = get_user(request)
    if not user:
        return redirect('accounts:login')

    return render(request, 'accounts/profile/cars/index.html', {
        'user': user,
        'brands': Brand.objects.all(),
        'fuels': Fuel.objects.all(),
        'transmissions': Transmission.objects.all(),
        'regions': Region.objects.all(),
        'mode': 'profile',
    })


def load_profile_more_cars(request):
    user = get_user(request)
    if not user:
        return JsonResponse({'cars': []}, status=403)
    
    offset = int(request.GET.get('offset', 0))
    load = int(request.GET.get('load', 6))

    qs = Car.objects.filter(seller_id=user.id)
    qs = get_cars_queryset(request, qs)

    cars = qs[offset:offset + load]
    data = [car_to_dict(c) for c in cars]

    return JsonResponse({'cars': data})




def admin_cars_view(request):
    user = get_user(request)
    if not (user and is_admin(request)):
        return redirect('accounts:profile')

    user_id = request.GET.get('user_id')

    return render(request, 'accounts/admin/cars/index.html', {
        'user': user,
        'user_id': user_id or '',
        'brands': Brand.objects.all(),
        'fuels': Fuel.objects.all(),
        'transmissions': Transmission.objects.all(),
        'regions': Region.objects.all(),
        'mode': 'admin',
    })

def load_admin_more_cars(request):
    user = get_user(request)
    if not (user and is_admin(request)):
        return JsonResponse({'cars': []}, status=403)

    offset = int(request.GET.get('offset', 0))
    load = int(request.GET.get('load', 6))

    user_id = request.GET.get('user_id')
    if not user_id:
        qs = Car.objects.all();
    else:
        qs = Car.objects.filter(seller_id=user_id)


    qs = get_cars_queryset(request, qs)
    

    cars = qs[offset:offset + load]
    data = [car_to_dict(c) for c in cars]

    return JsonResponse({'cars': data})



def car_to_dict(c):
    return {
        'id': c.id,
        'model': c.model.name if c.model else "Невідома модель",
        'brand': c.model.brand.name if c.model.brand else "Невідомий бренд",
        'year': c.year,
        'price': c.price,
        'fuel': c.fuel.name if c.fuel else "Невідоме пальне",
        'transmission': c.transmission.name if c.transmission else "Невідома коробка передач",
        'region': c.city.region.name if (c.city and c.city.region) else "Невідомий регіон",
        'image': c.image,
        'mileage': c.mileage,
        'seller_name': c.seller.name,
        'seller_surname': c.seller.surname,
    }