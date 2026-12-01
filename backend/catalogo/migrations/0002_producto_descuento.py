from django.core.validators import MaxValueValidator
from django.db import migrations, models

class Migration(migrations.Migration):
    dependencies = [('catalogo', '0001_initial')]
    operations = [
        migrations.AddField(model_name='producto', name='descuento', field=models.PositiveSmallIntegerField(default=0, validators=[MaxValueValidator(90)], help_text='Porcentaje de descuento (0 a 90)')),
        migrations.AddConstraint(model_name='producto', constraint=models.CheckConstraint(condition=models.Q(descuento__lte=90), name='producto_descuento_max_90')),
    ]
