from django.http import JsonResponse
from django.shortcuts import redirect, render, get_object_or_404
from accounts.views.admin.admin import is_admin
from accounts.views.profile.profile import get_user
from django.db.models import Q, Count
from main.models.car.car import Car
from main.models.car.car_type.brand import Brand
from main.models.car.car_type.model import Model
from main.models.location.city import City
from main.models.location.region import Region

def models_view(request):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    return render(request, 'accounts/admin/models/index.html', {
        'user': user,
        'brands': Brand.objects.all(),
    })


def load_more_models(request):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')
    
    offset = int(request.GET.get('offset', 0))
    load = int(request.GET.get('load', 6))

    search = request.GET.get('model_search')
    brand_id = request.GET.get('brand_id')

    qs = Model.objects.select_related('brand').annotate(
        car_count=Count('car')
    )

    if brand_id:
        qs = qs.filter(brand_id=brand_id)

    if search:
        qs = qs.filter(name__icontains=search)

    models = qs[offset:offset + load]

    return JsonResponse({
        'models': [
            {
                'id': m.id,
                'name': m.name,
                'brand': m.brand.name,
                'car_count': m.car_count,
            }
            for m in models
        ]
    })


def model_to_dict(m):
    return {
        'id': m.id,
        'name': m.name,
        'brand': m.brand.name,
        'car_count': m.car_count,
    }

def create_model_view(request):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    if request.method == "POST":
        Model.objects.create(
            name=request.POST.get('name'),
            brand_id=request.POST.get('brand'),
        )
        return redirect('accounts:admin_models')
    
    
    return render(request, 'accounts/admin/models/create.html', {
        'user': user,
        'brands': Brand.objects.all(),
    })


def edit_model_view(request, id):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    
    model = get_object_or_404(Model, id=id)


    if request.method == 'POST':
        model.name = request.POST.get('name')
        model.brand_id = request.POST.get('brand')

        model.save()

        next_url = request.POST.get('next')

        if next_url:
            return redirect(next_url)

        return redirect('accounts:admin_models')

    return render(request, 'accounts/admin/models/edit.html', {
        'user': user,
        'model': model,
        'brands': Brand.objects.all(),
    })

def delete_model_view(request, id):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    model = get_object_or_404(Model, id=id)
    model.delete()

    return redirect("accounts:admin_models")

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
