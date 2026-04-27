import cloudinary
from django.shortcuts import redirect, render, get_object_or_404
from eth_typing import ValidationError
from accounts.models.user.user import User
from accounts.views.admin.admin import is_admin
from accounts.views.profile.profile import get_user
from main.models.car.car import Car
from main.models.car.car_options.fuel import Fuel
from main.models.car.car_options.transmission import Transmission
from main.models.car.car_options.transport_type import TransportType
from django.utils.dateparse import parse_datetime
from main.models.car.car_type.brand import Brand
from main.models.car.car_type.model import Model
from main.models.car.image import CarImage
from main.models.location.city import City


def create_car_view(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('accounts:login')
    
    user = User.objects.get(id=user_id)

    if request.method == "POST":
        
        errors, brand_obj, model_obj = validate_brand_model(
            request.POST.get("brand"),
            request.POST.get("model")
        )

        if errors:
            return render(request, "car/create.html", {
                'user': user,
                'brands': Brand.objects.all(),
                'fuels':  Fuel.objects.all(),
                'transmissions': Transmission.objects.all(),
                'transport_types': TransportType.objects.all(),
                'cities': [],
            })

        car = Car.objects.create(
            model_id=model_obj.id,
            year=request.POST.get('year'),
            price=request.POST.get('price'),
            mileage=request.POST.get('mileage'),
            fuel_id=request.POST.get('fuel'),
            transmission_id=request.POST.get('transmission'),
            type_transport_id=request.POST.get('type_transport'),
            color=request.POST.get('color'),
            description = request.POST.get('description'),
            power = request.POST.get('power'),
            city_id = request.POST.get('city'),
            vin = request.POST.get('vin'),
            engine = request.POST.get('engine'),
            seller=user
        )

        image = request.FILES.get('image')
        if image:
            result = cloudinary.uploader.upload(image, folder="cars")
            car.image = result["secure_url"]

        CarImage.objects.filter(car=car).delete()
        old_images = request.POST.getlist('old_images[]')
        for i, img in enumerate(old_images):
            CarImage.objects.create(
                car=car,
                url=img,
                order=i
            )
            
        start_index = len(old_images)
        images = request.FILES.getlist('images')
        for i, img in enumerate(images, start=start_index):
            result = cloudinary.uploader.upload(img, folder="cars")

            CarImage.objects.create(
                car=car,
                url=result["secure_url"],
                order=i
            )

        images = request.POST.getlist('images[]')
        for i, img in enumerate(images):
            if img:
                CarImage.objects.create(
                    car_id=car.id,
                    url=img,
                    order=i
                )

        car.save()

        return redirect('accounts:profile_cars')
    
    
    return render(request, 'car/create.html', {
        'user': user,
        'brands': Brand.objects.all(),
        'fuels':  Fuel.objects.all(),
        'transmissions': Transmission.objects.all(),
        'transport_types': TransportType.objects.all(),
        'cities': [],
    })


def edit_profile_car_view(request, id):
    user = get_user(request)
    if not user:
        return redirect('accounts:login')
    
    car = get_object_or_404(Car, id=id)

    is_owner = car.seller_id == user.id
    if not is_owner:
        if is_admin(request):
            return redirect('accounts:admin_cars_edit', id=id)
        else:
            return redirect('accounts:profile')
        
    errors = {}

    if request.method == 'POST':

        errors, brand_obj, model_obj = validate_brand_model(
            request.POST.get("brand"),
            request.POST.get("model")
        )
        if errors:
            return render(request, "car/edit.html", {
                "errors": errors,
                "car": car,
                "brands": Brand.objects.all(),
                "fuels": Fuel.objects.all(),
                "cities": [],
                "transmissions": Transmission.objects.all(),
                "transport_types": TransportType.objects.all(),
            })

        car.model_id = model_obj.id
        car.year = request.POST.get('year')
        car.price = request.POST.get('price')
        car.mileage = request.POST.get('mileage')
        car.fuel_id = request.POST.get('fuel')
        car.transmission_id = request.POST.get('transmission')
        car.type_transport_id = request.POST.get('type_transport')
        car.color = request.POST.get('color')
       
        car.city_id = request.POST.get('city')
        car.description = request.POST.get('description')
        car.power = request.POST.get('power')
        car.engine = request.POST.get('engine')
        car.vin = request.POST.get('vin')

        car.save()

        image = request.FILES.get('image')
        if image:
            result = cloudinary.uploader.upload(image, folder="cars")
            car.image = result["secure_url"]

        CarImage.objects.filter(car=car).delete()
        old_images = request.POST.getlist('old_images[]')
        for i, img in enumerate(old_images):
            CarImage.objects.create(
                car=car,
                url=img,
                order=i
            )
        
        start_index = len(old_images)
        images = request.FILES.getlist('images')
        for i, img in enumerate(images, start=start_index):
            result = cloudinary.uploader.upload(img, folder="cars")

            CarImage.objects.create(
                car=car,
                url=result["secure_url"],
                order=i
            )



        next_url = request.POST.get('next')

        if next_url:
            return redirect(next_url)

        return redirect('accounts:profile_cars')

    return render(request, 'car/edit.html', {
        'user': user,
        'car': car,
        'brands': Brand.objects.all(),
        'fuels': Fuel.objects.all(),
        "cities": [],
        'transmissions': Transmission.objects.all(),
        'transport_types': TransportType.objects.all()
    })

def edit_admin_car_view(request, id):
    user = get_user(request)
    if not (user or is_admin(request)):
        return redirect('accounts:profile')
    

    car = get_object_or_404(Car, id=id)

    if request.method == 'POST':

        errors, brand_obj, model_obj = validate_brand_model(
            request.POST.get("brand"),
            request.POST.get("model")
        )

        if errors:
            return render(request, "accounts/admin/cars/edit.html", {
                "errors": errors,
                "car": car,
                "brands": Brand.objects.all(),
                "fuels": Fuel.objects.all(),
                "cities": [],
                "transmissions": Transmission.objects.all(),
                "transport_types": TransportType.objects.all(),
            })

        car.model_id = model_obj.id
        car.year = request.POST.get('year')
        car.price = request.POST.get('price')
        car.mileage = request.POST.get('mileage')
        car.fuel_id = request.POST.get('fuel')
        car.transmission_id = request.POST.get('transmission')
        car.type_transport_id = request.POST.get('type_transport')
        car.color = request.POST.get('color')
        car.description = request.POST.get('description')
        car.city_id = request.POST.get('city')
        car.engine = request.POST.get('engine')
        car.power = request.POST.get('power')
        car.vin = request.POST.get('vin')

        car.is_sold = 'is_sold' in request.POST

        seller_id = request.POST.get('seller')
        car.seller_id = seller_id if seller_id else None

        buyer_id = request.POST.get('buyer')
        car.buyer_id = buyer_id if buyer_id else None

        sold_at = request.POST.get('sold_at')
        car.sold_at = parse_datetime(sold_at) if sold_at else None

        car.save()

        image = request.FILES.get('image')
        if image:
            result = cloudinary.uploader.upload(image, folder="cars")
            car.image = result["secure_url"]

        CarImage.objects.filter(car=car).delete()
        old_images = request.POST.getlist('old_images[]')
        for i, img in enumerate(old_images):
            CarImage.objects.create(
                car=car,
                url=img,
                order=i
            )
        
        start_index = len(old_images)
        images = request.FILES.getlist('images')
        for i, img in enumerate(images, start=start_index):
            result = cloudinary.uploader.upload(img, folder="cars")

            CarImage.objects.create(
                car=car,
                url=result["secure_url"],
                order=i
            )

        next_url = request.POST.get('next')

        if next_url:
            return redirect(next_url)

        return redirect('accounts:admin_cars')

    return render(request, 'accounts/admin/cars/edit.html', {
        'user': user,
        'car': car,
        'brands': Brand.objects.all(),
        'fuels': Fuel.objects.all(),
        "cities": [],
        'transmissions': Transmission.objects.all(),
        'transport_types': TransportType.objects.all()
    })


def validate_brand_model(brand_id, model_id):
    errors = {}

    brand_obj = None
    model_obj = None

    if not brand_id:
        errors["brand"] = "Выберите бренд"
    else:
        try:
            brand_obj = Brand.objects.get(id=int(brand_id))
        except (Brand.DoesNotExist, ValueError, TypeError):
            errors["brand"] = "Бренд не існує"

    if not model_id:
        errors["model"] = "Выберите модель"
    else:
        try:
            model_obj = Model.objects.select_related("brand").get(id=int(model_id))
        except (Model.DoesNotExist, ValueError, TypeError):
            errors["model"] = "Модель не існує"

    if brand_obj and model_obj:
        if model_obj.brand_id != brand_obj.id:
            errors["model"] = "Модель не належить обраному бренду"

    return errors, brand_obj, model_obj