from django.db import models
from general.models.location.region import Region

class City(models.Model):
    name = models.CharField(max_length=100)
    region = models.ForeignKey(
        Region,
        on_delete=models.CASCADE,
        related_name="cities"
    )

    def __str__(self):
        return self.name