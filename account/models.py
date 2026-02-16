
from django.contrib.auth.models import AbstractUser
from django.db import models

from core.models import BaseModel

class User(AbstractUser, BaseModel):

    class Role(models.TextChoices):
        CLIENT = "client", "Client"
        WAITER = "waiter", "Waiter"
        ADMIN = "admin", "Admin"

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.CLIENT
    )

    phone = models.CharField(max_length=20, blank=True)
