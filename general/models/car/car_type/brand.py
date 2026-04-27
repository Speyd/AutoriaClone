from django.db import models

class Brand(models.Model):
    name = models.CharField(max_length=50)
    image = models.URLField() 

    def __str__(self):
        return self.name