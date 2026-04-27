from django.http import JsonResponse
from general.models.car.car_type.brand import Brand


def load_more_brands(request):
    try:
        offset = int(request.GET.get('offset', 0))
        load = int(request.GET.get('load', 6))
    except ValueError:
        offset = 0
        load = 6

    brands = Brand.objects.all().order_by('id')[offset:offset + load]
    data = [{'name': b.name, 'image': b.image} for b in brands]

    return JsonResponse({'brands': data})