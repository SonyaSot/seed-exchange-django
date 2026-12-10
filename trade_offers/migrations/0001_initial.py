from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    initial = True
    dependencies = [('seed_catalog', '0001_initial')]
    operations = [migrations.CreateModel(name='Offer', fields=[
        ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
        ('quantity', models.PositiveIntegerField(verbose_name='Количество для обмена')),
        ('wanted_crop', models.CharField(blank=True, max_length=100, verbose_name='Желаемая культура')),
        ('status', models.CharField(choices=[('open','Активно'),('closed','Закрыто'),('cancelled','Отменено')], default='open', max_length=12, verbose_name='Статус')),
        ('seed', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='offers', to='seed_catalog.seed', verbose_name='Партия семян')),
    ], options={'verbose_name':'Предложение обмена','verbose_name_plural':'Предложения обмена','ordering':['id']})]
