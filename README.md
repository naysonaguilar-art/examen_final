# Restaurante NAP — Examen Final Python Módulo II

## Configuración PostgreSQL (pgAdmin)
1. Abrir pgAdmin
2. Crear base de datos: `bd_restaurant_app_nap`
3. Usuario: `postgres` | Contraseña: `1234` | Puerto: `5432`

## Instalación
```bash
# Activar el entorno virtual
cd Examen_python\ ll/clases/restaurante_nap
..\vens.restaurante\Scripts\activate

# Instalar dependencias
pip install djangorestframework==3.16.0

# Aplicar migraciones
python manage.py migrate

# Crear superusuario (para Token Auth y Admin)
python manage.py createsuperuser

# Generar token para el superusuario
python manage.py drf_create_token <nombre_usuario>

# Ejecutar servidor
python manage.py runserver
```

## URLs principales
- **Home / Platos:**     http://127.0.0.1:8000/platos/
- **Meseros:**           http://127.0.0.1:8000/meseros/
- **Pedidos:**           http://127.0.0.1:8000/pedidos/
- **Admin:**             http://127.0.0.1:8000/admin/
- **Obtener Token:**     POST http://127.0.0.1:8000/api-token-auth/

## APIs del Examen

### a) ORM Consultas
| URL | Descripción |
|-----|-------------|
| GET /platos/orm/por-precio/ | Platos disponibles ordenados por precio |
| GET /platos/orm/pedidos-hoy/ | Pedidos del día de hoy |
| GET /platos/orm/mas-vendidos/ | Top 4 platos más vendidos |
| POST /platos/orm/actualizar-precio/ | +S/2 a todos los platos |

### b) VBC con DRF
| URL | Descripción |
|-----|-------------|
| GET /platos/api/ | Listar todos los platos |
| POST /platos/api/crear/ | Crear nuevo plato |

### c) Serializers
| URL | Descripción |
|-----|-------------|
| GET /meseros/api/ | Todos los meseros (serializer) |
| GET /pedidos/api/ | Todos los pedidos con mesero y platos |

### d) Búsqueda con filtros
| URL | Descripción |
|-----|-------------|
| GET /platos/api/buscar/?nombre=lomo | Buscar por nombre |
| GET /platos/api/buscar/?categoria=fondo | Buscar por categoría |
| GET /platos/api/buscar/?precio_min=10&precio_max=30 | Buscar por rango de precio |

### e) Endpoints protegidos con Token
| URL | Método | Header requerido |
|-----|--------|------------------|
| /pedidos/api/crear/ | POST | Authorization: Token <token> |
| /platos/api/<pk>/eliminar/ | DELETE | Authorization: Token <token> |
| /meseros/api/<pk>/editar/ | PUT | Authorization: Token <token> |

**Obtener token en Postman:**
```
POST http://127.0.0.1:8000/api-token-auth/
Body (form-data o JSON):
  username: admin
  password: tu_password
```

### f) Resumen Diario
```
GET http://127.0.0.1:8000/platos/api/resumen-diario/
```
