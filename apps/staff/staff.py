from django.db import models

from django.contrib.auth import get_user_model

User = get_user_model()
from core.models import BaseModel


class StaffProfile(BaseModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    position = models.CharField(max_length=100)
