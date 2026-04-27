from django.http import JsonResponse
from django.shortcuts import redirect, render, get_object_or_404
from accounts.views.admin.admin import is_admin
from accounts.views.profile.profile import get_user
from django.db.models import Q, Count
from main.models.car.car import Car
from main.models.car.car_options.transmission import Transmission

def transmissions_view(request):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    return render(request, 'accounts/admin/transmissions/index.html', {
        'user': user,
    })


def load_more_transmissions(request):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    offset = int(request.GET.get('offset', 0))
    load = int(request.GET.get('load', 6))
    transmission_search = request.GET.get('transmission_search')

    qs = Transmission.objects.annotate(
        car_count=Count('car')
    )
    if transmission_search:
        qs = qs.filter(
            Q(name__icontains=transmission_search)
        )


    transmissions = qs[offset:offset + load]
    data = [transmission_to_dict(c) for c in transmissions]
    return JsonResponse({'transmissions': data})



def transmission_to_dict(t):
    return {
        'id': t.id,
        'name': t.name,
        'car_count': t.car_count,
    }


def create_transmission_view(request):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    if request.method == "POST":
        Transmission.objects.create(
            name=request.POST.get('name'),
        )
        return redirect('accounts:admin_transmissions')
    
    
    return render(request, 'accounts/admin/transmissions/create.html', {
        'user': user,
    })


def edit_transmission_view(request, id):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    
    transmission = get_object_or_404(Transmission, id=id)


    if request.method == 'POST':
        transmission.name = request.POST.get('name')
        transmission.save()

        next_url = request.POST.get('next')

        if next_url:
            return redirect(next_url)

        return redirect('accounts:admin_transmissions')

    return render(request, 'accounts/admin/transmissions/edit.html', {
        'user': user,
        'transmission': transmission
    })

def delete_transmission_view(request, id):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    transmission = get_object_or_404(Transmission, id=id)
    transmission.delete()

    return redirect("accounts:admin_transmissions")