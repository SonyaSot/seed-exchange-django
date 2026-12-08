from django.db import models

class Offer(models.Model):
    STATUS = [('open', 'Активно'), ('closed', 'Закрыто'), ('cancelled', 'Отменено')]
    seed = models.ForeignKey('seed_catalog.Seed', on_delete=models.PROTECT,
                             related_name='offers', verbose_name='Партия семян')
    quantity = models.PositiveIntegerField('Количество для обмена')
    wanted_crop = models.CharField('Желаемая культура', max_length=100, blank=True)
    status = models.CharField('Статус', max_length=12, choices=STATUS, default='open')

    class Meta:
        verbose_name = 'Предложение обмена'
        verbose_name_plural = 'Предложения обмена'
        ordering = ['id']

    def __str__(self):
        return f'Предложение №{self.pk}: {self.seed.crop}'
