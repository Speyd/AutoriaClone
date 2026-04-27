from django.db import models
from general.models.car.car_options.fuel import Fuel
from general.models.car.car_options.transmission import Transmission
from general.models.car.car_options.transport_type import TransportType
from general.models.car.car_type.model import Model
from general.models.location.city import City



class Car(models.Model):

    model = models.ForeignKey(Model, on_delete=models.CASCADE)
    year = models.PositiveSmallIntegerField()
    price = models.IntegerField()
    mileage = models.IntegerField(help_text="Пробег в км")
    fuel = models.ForeignKey(Fuel, on_delete=models.SET_NULL, null=True, blank=True)
    transmission = models.ForeignKey(Transmission, on_delete=models.SET_NULL, null=True, blank=True)
    engine = models.FloatField(help_text="Объем двигателя")
    power = models.IntegerField(help_text="Лошадиные силы")
    city = models.ForeignKey(City, on_delete=models.SET_NULL, null=True, blank=True)
    vin = models.CharField(max_length=20, blank=True)
    color = models.CharField(max_length=30)
    description = models.TextField()
    image = models.URLField()
    
    created_at = models.DateTimeField(auto_now_add=True)
    type_transport = models.ForeignKey(TransportType, on_delete=models.SET_NULL, null=True, blank=True)


    tx_hash = models.CharField(max_length=100, null=True, blank=True)

    def __str__(self):
        return f"{self.model.brand} {self.model.name} {self.year}"
    