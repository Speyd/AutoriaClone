from django.http import JsonResponse
from django.shortcuts import redirect, render, get_object_or_404
from accounts.views.admin.admin import is_admin
from accounts.views.profile.profile import get_user
from django.db.models import Q, Count
from main.models.car.car import Car
from main.models.car.car_options.fuel import Fuel

def fuels_view(request):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    return render(request, 'accounts/admin/fuels/index.html', {
        'user': user,
    })


def load_more_fuels(request):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    offset = int(request.GET.get('offset', 0))
    load = int(request.GET.get('load', 6))
    fuel_search = request.GET.get('fuel_search')

    qs = Fuel.objects.annotate(
        car_count=Count('car')
    )

    if fuel_search:
        qs = qs.filter(
            Q(name__icontains=fuel_search)
        )


    fuels = qs[offset:offset + load]
    data = [fuel_to_dict(c) for c in fuels]

    return JsonResponse({'fuels': data})



def fuel_to_dict(f):
    return {
        'id': f.id,
        'name': f.name,
        'car_count': f.car_count,
    }


def create_fuel_view(request):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    if request.method == "POST":
        Fuel.objects.create(
            name=request.POST.get('name'),
        )
        return redirect('accounts:admin_fuels')
    
    
    return render(request, 'accounts/admin/fuels/create.html', {
        'user': user,
    })


def edit_fuel_view(request, id):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    
    fuel = get_object_or_404(Fuel, id=id)


    if request.method == 'POST':
        fuel.name = request.POST.get('name')
        fuel.save()

        next_url = request.POST.get('next')

        if next_url:
            return redirect(next_url)

        return redirect('accounts:admin_fuels')

    return render(request, 'accounts/admin/fuels/edit.html', {
        'user': user,
        'fuel': fuel
    })

def delete_fuel_view(request, id):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    fuel = get_object_or_404(Fuel, id=id)
    fuel.delete()

    return redirect("accounts:admin_fuels")