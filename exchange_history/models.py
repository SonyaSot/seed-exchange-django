from django.db import models

class Exchange(models.Model):
    offer = models.ForeignKey('trade_offers.Offer', on_delete=models.PROTECT,
                              related_name='exchanges', verbose_name='Предложение')
    requester = models.CharField('Участник обмена', max_length=100)
    requester_seed = models.ForeignKey('seed_catalog.Seed', on_delete=models.PROTECT,
                                      related_name='requested_exchanges',
                                      verbose_name='Встречная партия семян')
    offered_quantity = models.PositiveIntegerField('Отдано семян')
    requested_quantity = models.PositiveIntegerField('Получено семян')
    ratio = models.FloatField('Соотношение', default=1)
    status = models.CharField('Результат обмена', max_length=100, default='Обмен возможен')

    class Meta:
        verbose_name = 'Обмен'
        verbose_name_plural = 'История обменов'
        ordering = ['id']

    def __str__(self):
        return f'Обмен №{self.pk} — {self.requester}'
