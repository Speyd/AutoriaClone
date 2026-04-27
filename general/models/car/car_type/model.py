from django.db import models
from general.models.car.car_type.brand import Brand

class Model(models.Model):
    name = models.CharField(max_length=100)
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('name', 'brand')

    def __str__(self):
        return f"{self.name}"