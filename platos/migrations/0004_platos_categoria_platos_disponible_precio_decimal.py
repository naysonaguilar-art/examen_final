from django.db import migrations, models

class Migration(migrations.Migration):
    dependencies = [
        ('platos', '0003_platos_nombre_platos_precio'),
    ]
    operations = [
        migrations.AddField(
            model_name='platos',
            name='categoria',
            field=models.CharField(
                choices=[('entrada','Entrada'),('fondo','Fondo'),('postre','Postre'),('bebida','Bebida')],
                default='fondo', max_length=20
            ),
        ),
        migrations.AddField(
            model_name='platos',
            name='disponible',
            field=models.BooleanField(default=True),
        ),
        migrations.AlterField(
            model_name='platos',
            name='precio',
            field=models.DecimalField(decimal_places=2, default=0, max_digits=8),
        ),
    ]
