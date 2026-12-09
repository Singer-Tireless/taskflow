from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    description = models.TextField(blank=True, verbose_name="Описание")


    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"