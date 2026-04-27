from django.contrib import admin
from general.models.car.car import Car
from general.models.car.car_options.fuel import Fuel
from general.models.car.car_options.transmission import Transmission
from general.models.car.car_options.transport_type import TransportType
from general.models.car.car_type.brand import Brand
from general.models.car.car_type.model import Model
from general.models.car.favorite_car import FavoriteCar
from general.models.car.image import CarImage
from general.models.location.city import City
from general.models.location.region import Region

admin.site.register(Fuel)
admin.site.register(Transmission)
admin.site.register(TransportType)
admin.site.register(FavoriteCar)

admin.site.register(Brand)
admin.site.register(Model)

admin.site.register(Region)
admin.site.register(City)


class CarImageInline(admin.TabularInline):
    model = CarImage
    extra = 1
    fields = ['url', 'order']

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    inlines = [CarImageInline]