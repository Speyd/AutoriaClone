from django.http import JsonResponse
from django.shortcuts import redirect, render
from account.models.user.user import User
from general.models.car.car import Car
from general.models.car.car_type.brand import Brand
from general.models.car.car_type.model import Model
from general.models.car.favorite_car import FavoriteCar
from general.models.location.city import City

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



def city_search(request):
    q = request.GET.get("q", "")

    cities = City.objects.select_related("region") \
        .filter(name__icontains=q)[:10]

    return JsonResponse([
        {
            "id": c.id,
            "name": c.name,
            "region": c.region.name
        }
        for c in cities
    ], safe=False)

def model_search(request):
    q = request.GET.get("q", "")
    brand_id = request.GET.get("brand_id")

    qs = Model.objects.select_related("brand")

    if brand_id:
        qs = qs.filter(brand_id=brand_id)

    if q:
        qs = qs.filter(name__icontains=q)

    qs = qs[:10]

    return JsonResponse([
        {
            "id": m.id,
            "name": m.name,
            "brand": m.brand.name
        }
        for m in qs
    ], safe=False)

def brand_search(request):
    q = request.GET.get("q", "")
    qs = Brand.objects.all()

    if q:
        qs = qs.filter(name__icontains=q)

    qs = qs[:10]

    return JsonResponse([
        {
            "id": m.id,
            "name": m.name,
        }
        for m in qs
    ], safe=False)