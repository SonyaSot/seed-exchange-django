from django.db import models
from django.urls import reverse

class Seed(models.Model):
    owner = models.CharField('Владелец', max_length=100)
    crop = models.CharField('Культура', max_length=100, db_index=True)
    variety = models.CharField('Сорт', max_length=120)
    quantity = models.PositiveIntegerField('Количество')
    harvest_year = models.PositiveIntegerField('Год урожая')
    image = models.ImageField('Фото семян', upload_to='seeds/', blank=True, null=True)

    class Meta:
        verbose_name = 'Партия семян'
        verbose_name_plural = 'Партии семян'
        ordering = ['crop', 'variety', 'id']

    def __str__(self):
        return f'{self.crop} «{self.variety}» — {self.owner}'

    def get_absolute_url(self):
        return reverse('seed_catalog:detail', args=[self.pk])
