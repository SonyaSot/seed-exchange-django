from django.db import models
from django.urls import reverse

class Seed(models.Model):
    owner = models.CharField('Владелец', max_length=100)
    crop = models.CharField('Культура', max_length=100, db_index=True)
    variety = models.CharField('Сорт', max_length=120)
    quantity = models.PositiveIntegerField('Количество')
    harvest_year = models.PositiveIntegerField('Год урожая')
    image = models.ImageField('Фото семян', upload_to='seeds/', blank=True, null=True)
    owner_user = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True, blank=True, related_name='seed_batches', verbose_name='Учётная запись владельца')

    class Meta:
        verbose_name = 'Партия семян'
        verbose_name_plural = 'Партии семян'
        ordering = ['crop', 'variety', 'id']

    def __str__(self):
        return f'{self.crop} «{self.variety}» — {self.owner}'

    def get_absolute_url(self):
        return reverse('seed_catalog:detail', args=[self.pk])


class SeedComment(models.Model):
    seed = models.ForeignKey(Seed,on_delete=models.CASCADE,related_name='comments',verbose_name='Партия семян')
    author = models.ForeignKey('accounts.User',on_delete=models.CASCADE,verbose_name='Автор')
    text = models.TextField('Комментарий',max_length=1000)
    created_at = models.DateTimeField('Создан',auto_now_add=True)
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Комментарий'
        verbose_name_plural = 'Комментарии'
    def __str__(self):
        return f'{self.author}: {self.text[:40]}'
 