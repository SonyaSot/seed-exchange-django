from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion
class Migration(migrations.Migration):
    dependencies=[('seed_catalog','0002_seed_image'),migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations=[migrations.AddField(model_name='seed',name='owner_user',field=models.ForeignKey(blank=True,null=True,on_delete=django.db.models.deletion.SET_NULL,related_name='seed_batches',to=settings.AUTH_USER_MODEL,verbose_name='Учётная запись владельца'))]
