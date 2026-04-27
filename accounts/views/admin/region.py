from django.http import JsonResponse
from django.shortcuts import redirect, render, get_object_or_404
from accounts.views.admin.admin import is_admin
from accounts.views.profile.profile import get_user
from django.db.models import Q, Count
from main.models.car.car import Car
from main.models.location.region import Region

def regions_view(request):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    return render(request, 'accounts/admin/regions/index.html', {
        'user': user,
    })


def load_more_regions(request):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    offset = int(request.GET.get('offset', 0))
    load = int(request.GET.get('load', 6))
    region_search = request.GET.get('region_search')

    qs = Region.objects.annotate(
        car_count=Count('cities__car')
    )

    if region_search:
        qs = qs.filter(
            Q(name__icontains=region_search)
        )


    regions = qs[offset:offset + load]
    data = [region_to_dict(c) for c in regions]

    return JsonResponse({'regions': data})



def region_to_dict(r):
    return {
        'id': r.id,
        'name': r.name,
        'car_count': r.car_count,
    }


def create_region_view(request):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    if request.method == "POST":
        Region.objects.create(
            name=request.POST.get('name'),
        )
        return redirect('accounts:admin_regions')
    
    
    return render(request, 'accounts/admin/regions/create.html', {
        'user': user,
    })


def edit_region_view(request, id):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    
    region = get_object_or_404(Region, id=id)


    if request.method == 'POST':
        region.name = request.POST.get('name')
        region.save()

        next_url = request.POST.get('next')

        if next_url:
            return redirect(next_url)

        return redirect('accounts:admin_regions')

    return render(request, 'accounts/admin/regions/edit.html', {
        'user': user,
        'region': region
    })

def delete_region_view(request, id):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    region = get_object_or_404(Region, id=id)
    region.delete()

    return redirect("accounts:admin_regions")