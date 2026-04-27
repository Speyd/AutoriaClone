from django.shortcuts import get_object_or_404, render
from general.models.car.car_options.fuel import Fuel
from general.models.car.car_options.transmission import Transmission
from general.models.car.car_options.transport_type import TransportType
from general.models.car.car_type.brand import Brand
from general.models.location.region import Region


def index(request):
    brands = Brand.objects.all()
    fuels = Fuel.objects.all()
    transmissions = Transmission.objects.all()
    transport_types = TransportType.objects.all()
    regions = Region.objects.all()

    return render(request, 'main/index.html', {
        "brands": brands,
        "fuels": fuels,
        "transmissions": transmissions,
        "transport_types": transport_types,
        "regions": regions
    })