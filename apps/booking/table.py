from django.db import models

from core.models import BaseModel


class Table(BaseModel):
    number = models.PositiveIntegerField(unique=True)
    seats = models.PositiveIntegerField()
    is_available = models.BooleanField(default=True)
