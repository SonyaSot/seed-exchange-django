from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [migrations.CreateModel(name='Seed', fields=[
        ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
        ('owner', models.CharField(max_length=100, verbose_name='Владелец')),
        ('crop', models.CharField(db_index=True, max_length=100, verbose_name='Культура')),
        ('variety', models.CharField(max_length=120, verbose_name='Сорт')),
        ('quantity', models.PositiveIntegerField(verbose_name='Количество')),
        ('harvest_year', models.PositiveIntegerField(verbose_name='Год урожая')),
    ], options={'verbose_name':'Партия семян','verbose_name_plural':'Партии семян','ordering':['crop','variety','id']})]
