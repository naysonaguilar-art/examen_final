from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    dependencies = [
        ('pedido',    '0001_initial'),
        ('meseros',   '0004_meseros_edad_meseros_nacionalidad_meseros_nombre'),
        ('platos',    '0004_platos_categoria_platos_disponible_precio_decimal'),
    ]
    operations = [
        migrations.AddField(
            model_name='pedido',
            name='mesero',
            field=models.ForeignKey(
                blank=True, null=True,
                on_delete=django.db.models.deletion.SET_NULL,
                to='meseros.meseros'
            ),
        ),
        migrations.AddField(
            model_name='pedido',
            name='estado',
            field=models.CharField(
                choices=[('pendiente','Pendiente'),('entregado','Entregado'),('pagado','Pagado')],
                default='pendiente', max_length=20
            ),
        ),
        migrations.AddField(
            model_name='pedido',
            name='total',
            field=models.DecimalField(decimal_places=2, default=0, max_digits=10),
        ),
        migrations.CreateModel(
            name='PedidoDetalle',
            fields=[
                ('id',       models.BigAutoField(auto_created=True, primary_key=True, serialize=False)),
                ('cantidad', models.PositiveIntegerField(default=1)),
                ('subtotal', models.DecimalField(decimal_places=2, default=0, max_digits=8)),
                ('pedido',   models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,
                                               related_name='detalles', to='pedido.pedido')),
                ('plato',    models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,
                                               to='platos.platos')),
            ],
        ),
    ]
