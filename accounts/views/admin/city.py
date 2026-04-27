from django.http import JsonResponse
from django.shortcuts import redirect, render, get_object_or_404
from accounts.views.admin.admin import is_admin
from accounts.views.profile.profile import get_user
from django.db.models import Q, Count
from main.models.car.car import Car
from main.models.location.city import City
from main.models.location.region import Region

def cities_view(request):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    return render(request, 'accounts/admin/cities/index.html', {
        'user': user,
        'regions': Region.objects.all(),
    })


def load_more_cities(request):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    offset = int(request.GET.get('offset', 0))
    load = int(request.GET.get('load', 6))
    city_search = request.GET.get('city_search')
    region_id = request.GET.get('region_id')

    qs = City.objects.annotate(
        car_count=Count('car')
    )

    if city_search:
        qs = qs.filter(
            Q(name__icontains=city_search)
        )
    if region_id:
        qs = qs.filter(
            Q(region_id=region_id)
        )

    cities = qs[offset:offset + load]
    data = [city_to_dict(c) for c in cities]

    return JsonResponse({'cities': data})



def city_to_dict(c):
    return {
        'id': c.id,
        'name': c.name,
        'region': c.region.name,
        'car_count': Car.objects.filter(city=c).count(),
    }

def create_city_view(request):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    if request.method == "POST":
        City.objects.create(
            name=request.POST.get('name'),
            region_id=request.POST.get('region'),
        )
        return redirect('accounts:admin_cities')
    
    
    return render(request, 'accounts/admin/cities/create.html', {
        'user': user,
        'regions': Region.objects.all(),
    })


def edit_city_view(request, id):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    
    city = get_object_or_404(City, id=id)


    if request.method == 'POST':
        city.name = request.POST.get('name')
        city.region_id = request.POST.get('region')

        city.save()

        next_url = request.POST.get('next')

        if next_url:
            return redirect(next_url)

        return redirect('accounts:admin_cities')

    return render(request, 'accounts/admin/cities/edit.html', {
        'user': user,
        'city': city,
        'regions': Region.objects.all(),
    })

def delete_city_view(request, id):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    city = get_object_or_404(City, id=id)
    city.delete()

    return redirect("accounts:admin_cities")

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