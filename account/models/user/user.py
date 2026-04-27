from datetime import timedelta
from django.utils import timezone
from django.db import models
from account.models.user.role import Role
from general.models.location.city import City

class User(models.Model):
    name = models.CharField(max_length=50)
    surname = models.CharField(max_length=50, null=True)
    phone = models.CharField(max_length=30, unique=True, null=True, blank=True)
    email = models.CharField(max_length=100, unique=True)
    city = models.ForeignKey(City, on_delete=models.PROTECT, null=True, blank=True)
    role = models.ForeignKey(Role, on_delete=models.PROTECT, null=True, blank=True)
    
    password = models.CharField(max_length=128, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    last_online_at = models.DateTimeField(null=True, blank=True)

    image = models.URLField(null=True, blank=True)

    def __str__(self):
        return self.name or self.email

    @property
    def is_online(self):
        if not self.last_online_at:
            return False

        return timezone.now() - self.last_online_at <= timedelta(minutes=5)
    