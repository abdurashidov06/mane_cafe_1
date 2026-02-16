from django.db import models

from apps.menu.category import Category
from core.models import BaseModel


class Product(BaseModel):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')

    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=12, decimal_places=2)

    image = models.ImageField(upload_to='products/')
    is_available = models.BooleanField(default=True)
