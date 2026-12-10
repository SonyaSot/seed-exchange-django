from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    initial = True
    dependencies = [('seed_catalog', '0001_initial'),('trade_offers','0001_initial')]
    operations = [migrations.CreateModel(name='Exchange', fields=[
        ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
        ('requester', models.CharField(max_length=100, verbose_name='Участник обмена')),
        ('offered_quantity', models.PositiveIntegerField(verbose_name='Отдано семян')),
        ('requested_quantity', models.PositiveIntegerField(verbose_name='Получено семян')),
        ('ratio', models.FloatField(default=1, verbose_name='Соотношение')),
        ('status', models.CharField(default='Обмен возможен', max_length=100, verbose_name='Результат обмена')),
        ('offer', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='exchanges', to='trade_offers.offer', verbose_name='Предложение')),
        ('requester_seed', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='requested_exchanges', to='seed_catalog.seed', verbose_name='Встречная партия семян')),
    ], options={'verbose_name':'Обмен','verbose_name_plural':'История обменов','ordering':['id']})]
