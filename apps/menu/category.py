from django.db import models

from core.models import BaseModel


class Category(BaseModel):
    name = models.CharField(max_length=255)
    image = models.ImageField(upload_to='categories/', blank=True)
