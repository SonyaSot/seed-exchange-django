"""Отдельная учётная запись Django; не совпадает с текстовым owner из JSON."""
from django.contrib.auth.models import AbstractUser
from django.db import models
class User(AbstractUser):
    city=models.CharField('Город',max_length=100,blank=True)
    about=models.TextField('О себе',blank=True)
    class Meta:
        verbose_name='Пользователь'
        verbose_name_plural='Пользователи'
    def __str__(self):
        return self.username
