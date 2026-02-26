"""
Script para cargar datos de prueba en la BD.
Ejecutar con: python manage.py shell < cargar_datos.py
"""
import os, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'restaurante_nap.settings')

# ── Meseros ───────────────────────────────────────────────
from meseros.models import Meseros

meseros_data = [
    {"nombre": "Carlos Quispe",   "nacionalidad": "Peruana",   "edad": 28},
    {"nombre": "Ana Torres",      "nacionalidad": "Peruana",   "edad": 24},
    {"nombre": "Luis Mamani",     "nacionalidad": "Boliviana", "edad": 31},
]
for d in meseros_data:
    obj, created = Meseros.objects.get_or_create(nombre=d["nombre"], defaults=d)
    print(f"  Mesero {'creado' if created else 'ya existe'}: {obj.nombre}")

# ── Comensales ────────────────────────────────────────────
from comensales.models import Comensales

comensales_data = [
    {"nombre": "María",  "apellido": "García",   "DNI": "12345678"},
    {"nombre": "Pedro",  "apellido": "Flores",   "DNI": "87654321"},
    {"nombre": "Lucía",  "apellido": "Ríos",     "DNI": "11223344"},
]
for d in comensales_data:
    obj, created = Comensales.objects.get_or_create(DNI=d["DNI"], defaults=d)
    print(f"  Comensal {'creado' if created else 'ya existe'}: {obj.nombre}")

# ── Platos ────────────────────────────────────────────────
from platos.models import Platos

platos_data = [
    {"nombre": "Aji de Gallina",    "precio": 20.00, "categoria": "fondo",   "disponible": True},
    {"nombre": "Ceviche Mixto",     "precio": 35.00, "categoria": "entrada", "disponible": True},
    {"nombre": "Lomo Saltado",      "precio": 30.00, "categoria": "fondo",   "disponible": True},
    {"nombre": "Pollo a la Brasa",  "precio": 25.00, "categoria": "fondo",   "disponible": True},
    {"nombre": "Arroz con Leche",   "precio": 10.00, "categoria": "postre",  "disponible": True},
    {"nombre": "Chicha Morada",     "precio":  8.00, "categoria": "bebida",  "disponible": True},
    {"nombre": "Pachamanca",        "precio": 40.00, "categoria": "fondo",   "disponible": True},
    {"nombre": "Causa Limeña",      "precio": 18.00, "categoria": "entrada", "disponible": True},
]
platos_objs = {}
for d in platos_data:
    obj, created = Platos.objects.get_or_create(nombre=d["nombre"], defaults=d)
    platos_objs[d["nombre"]] = obj
    print(f"  Plato {'creado' if created else 'ya existe'}: {obj.nombre} S/{obj.precio}")

# ── Pedidos con detalles ──────────────────────────────────
from pedido.models import Pedido, PedidoDetalle
from django.utils import timezone

comensales_list = list(Comensales.objects.all())
meseros_list    = list(Meseros.objects.all())

pedidos_data = [
    # (comensal_idx, mesero_idx, [(nombre_plato, cantidad)])
    (0, 0, [("Aji de Gallina", 3),  ("Chicha Morada", 2)]),
    (1, 1, [("Lomo Saltado", 2),    ("Ceviche Mixto", 1)]),
    (2, 2, [("Aji de Gallina", 2),  ("Arroz con Leche", 1)]),
    (0, 0, [("Pollo a la Brasa", 4),("Chicha Morada", 3)]),
    (1, 1, [("Lomo Saltado", 1),    ("Causa Limeña", 2)]),
]

print("\n  Creando pedidos de HOY...")
for ci, mi, items in pedidos_data:
    pedido = Pedido.objects.create(
        comensales = comensales_list[ci],
        mesero     = meseros_list[mi],
        estado     = "pagado",
    )
    total = 0
    for nombre_plato, cantidad in items:
        plato = platos_objs[nombre_plato]
        det   = PedidoDetalle.objects.create(
            pedido=pedido, plato=plato, cantidad=cantidad
        )
        total += det.subtotal
    pedido.total = total
    pedido.save()
    print(f"  Pedido #{pedido.id} — {pedido.comensales} — S/{pedido.total}")

print("\n✅ Datos de prueba cargados correctamente.")
print("   Ahora prueba estas URLs:")
print("   GET /api/platos/orm/por-precio/")
print("   GET /api/platos/orm/pedidos-hoy/")
print("   GET /api/platos/orm/mas-vendidos/")
print("   GET /api/platos/resumen-diario/")
