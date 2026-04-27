from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render
from account.views.profile.profile import get_user
from config import settings
from general.models.car.car import Car
from django.db.models import Q
from general.models.car.favorite_car import FavoriteCar

def car_detail(request, car_id):
    car = get_object_or_404(Car, id=car_id)
    user = get_user(request)

    return render(request, 'car/index.html', {
        'car': car,
        'user': user,
        'receiver_wallet': settings.RECEIVER_WALLET
    })


def load_more_cars(request):
    offset = int(request.GET.get('offset', 0))
    load = int(request.GET.get('load', 6))

    
    cars_qs = Car.objects.filter(is_sold=False).all()

    user = get_user(request)
    if user:
       cars_qs = cars_qs.exclude(seller_id=user.id)

    
    
    cars_qs = get_cars_queryset(request, cars_qs)
    cars = cars_qs[offset:offset + load]

    data = [{
        'id': c.id,
        'model': c.model.name if c.model else "Невідома модель",
        'brand': c.model.brand.name if c.model.brand else "Невідомий бренд",
        'year': c.year,
        'price': c.price,
        'fuel': c.fuel.name if c.fuel else "Невідоме пальне",
        'transmission': c.transmission.name if c.transmission else "Невідома коробка передач",
        'city': c.city.name if c.city else "Невідоме місто",
        'region': c.city.region.name if (c.city and c.city.region) else "Невідомий регіон",
        'image': c.image,
        'is_favorite': FavoriteCar.objects.filter(user_id=user.id, car_id=c.id).exists() if user else False,
        'mileage': c.mileage,
        'seller_name': c.seller.name,
        'seller_surname': c.seller.surname,
    } for c in cars]

    return JsonResponse({'cars': data})


def get_cars_queryset(request, base_qs):
    sort = request.GET.get('sort', '')

    brand = request.GET.get('brand')
    type_transport = request.GET.get('type_transport')
    fuel = request.GET.get('fuel')
    transmission = request.GET.get('transmission')

    year_min = request.GET.get('year_min')
    year_max = request.GET.get('year_max')
    price_min = request.GET.get('price_min')
    price_max = request.GET.get('price_max')
    region = request.GET.get('region')
    is_sold = request.GET.get('is_sold')
    seller_search = request.GET.get('seller_search')

    if brand:
        base_qs = base_qs.filter(model__brand_id=brand)
    if type_transport:
        base_qs = base_qs.filter(type_transport_id=type_transport)
    if fuel:
        base_qs = base_qs.filter(fuel_id=fuel)
    if transmission:
        base_qs = base_qs.filter(transmission_id=transmission)
    if region:
        base_qs = base_qs.filter(city__region_id=region)

    if is_sold in ['sold', 'available']:
        base_qs = base_qs.filter(is_sold=(is_sold == 'sold'))

    if year_min:
        base_qs = base_qs.filter(year__gte=year_min)
    if year_max:
        base_qs = base_qs.filter(year__lte=year_max)

    if price_min:
        base_qs = base_qs.filter(price__gte=price_min)
    if price_max:
        base_qs = base_qs.filter(price__lte=price_max)

    if seller_search:
        base_qs = base_qs.filter(
            Q(seller__name__icontains=seller_search) |
            Q(seller__surname__icontains=seller_search) |
            Q(seller__name__icontains=seller_search.split(' ')[0]) |
            Q(seller__surname__icontains=seller_search.split(' ')[-1])
    )


    if sort == "price_asc":
        base_qs = base_qs.order_by('price')
    elif sort == "price_desc":
        base_qs = base_qs.order_by('-price')
    elif sort == "year_asc":
        base_qs = base_qs.order_by('year')
    elif sort == "year_desc":
        base_qs = base_qs.order_by('-year')
    elif sort == "mileage_asc":
        base_qs = base_qs.order_by('mileage')
    elif sort == "mileage_desc":
        base_qs = base_qs.order_by('-mileage')
    elif sort == "seller_asc":
        base_qs = base_qs.order_by('seller__name', 'seller__surname')
    elif sort == "seller_desc":
        base_qs = base_qs.order_by('-seller__name', '-seller__surname')
    else:
        base_qs = base_qs.order_by('id')



    return base_qs