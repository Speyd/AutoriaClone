import cloudinary
from django.http import JsonResponse
from django.shortcuts import redirect, render, get_object_or_404
from accounts.views.admin.admin import is_admin
from accounts.views.profile.profile import get_user
from django.db.models import Q, Count

from main.models.car.car import Car
from main.models.car.car_type.brand import Brand

def brands_view(request):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    return render(request, 'accounts/admin/brands/index.html', {
        'user': user,
    })


def load_more_brands(request):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    offset = int(request.GET.get('offset', 0))
    load = int(request.GET.get('load', 6))
    brand_search = request.GET.get('brand_search')

    qs = Brand.objects.annotate(
        car_count=Count('model__car')
    )
    
    if brand_search:
        qs = qs.filter(
            Q(name__icontains=brand_search)
        )


    brands = qs[offset:offset + load]
    data = [brand_to_dict(c) for c in brands]

    return JsonResponse({'brands': data})



def brand_to_dict(b):
    return {
        'id': b.id,
        'image': b.image,
        'name': b.name,
        'car_count': b.car_count,
    }

def create_brand_view(request):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    if request.method == "POST":
        brand = Brand.objects.create(
            name=request.POST.get('name'),
        )

        image_file = request.FILES.get("image")
        if image_file:
            result = cloudinary.uploader.upload(
                image_file,
                folder="brands",
                overwrite=True
            )
            brand.image = result["secure_url"]

        brand.save()

        return redirect('accounts:admin_brands')
    
    
    return render(request, 'accounts/admin/brands/create.html', {
        'user': user,
    })


def edit_brand_view(request, id):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    
    brand = get_object_or_404(Brand, id=id)


    if request.method == 'POST':
        brand.name = request.POST.get('name')
        
        image_file = request.FILES.get("image")
        if image_file:
            result = cloudinary.uploader.upload(
                image_file,
                folder="brands",
                overwrite=True
            )
            brand.image = result["secure_url"]

        brand.save()

        next_url = request.POST.get('next')

        if next_url:
            return redirect(next_url)

        return redirect('accounts:admin_brands')

    return render(request, 'accounts/admin/brands/edit.html', {
        'user': user,
        'brand': brand
    })

def delete_brand_view(request, id):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')

    brand = get_object_or_404(Brand, id=id)
    brand.delete()

    return redirect("accounts:admin_brands")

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