from django.http import JsonResponse
from django.shortcuts import redirect, render, get_object_or_404
from accounts.views.admin.admin import is_admin
from accounts.views.profile.profile import get_user
from django.db.models import Q, Count
from main.models.car.car import Car
from main.models.car.car_options.transmission import Transmission
from main.models.car.car_options.transport_type import TransportType

def type_transports_view(request):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    return render(request, 'accounts/admin/type_transports/index.html', {
        'user': user,
    })


def load_more_type_transports(request):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    offset = int(request.GET.get('offset', 0))
    load = int(request.GET.get('load', 6))
    type_transport_search = request.GET.get('type_transport_search')

    qs = TransportType.objects.annotate(
        car_count=Count('car')
    )

    if type_transport_search:
        qs = qs.filter(
            Q(name__icontains=type_transport_search)
        )


    type_transports = qs[offset:offset + load]
    data = [type_transport_to_dict(c) for c in type_transports]
    return JsonResponse({'type_transports': data})



def type_transport_to_dict(t):
    return {
        'id': t.id,
        'name': t.name,
        'car_count': t.car_count,
    }


def create_type_transport_view(request):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    if request.method == "POST":
        TransportType.objects.create(
            name=request.POST.get('name'),
        )
        return redirect('accounts:admin_type_transports')
    
    
    return render(request, 'accounts/admin/type_transports/create.html', {
        'user': user,
    })


def edit_type_transport_view(request, id):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    
    type_transport = get_object_or_404(TransportType, id=id)


    if request.method == 'POST':
        type_transport.name = request.POST.get('name')
        type_transport.save()

        next_url = request.POST.get('next')

        if next_url:
            return redirect(next_url)

        return redirect('accounts:admin_type_transports')

    return render(request, 'accounts/admin/type_transports/edit.html', {
        'user': user,
        'type_transport': type_transport
    })

def delete_type_transport_view(request, id):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    type_transport = get_object_or_404(TransportType, id=id)
    type_transport.delete()

    return redirect("accounts:admin_type_transports")