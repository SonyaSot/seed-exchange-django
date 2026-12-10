from django.db import migrations, models
class Migration(migrations.Migration):
    dependencies = [('seed_catalog', '0001_initial')]
    operations = [migrations.AddField(model_name='seed', name='image', field=models.ImageField(blank=True, null=True, upload_to='seeds/', verbose_name='Фото семян'))]
