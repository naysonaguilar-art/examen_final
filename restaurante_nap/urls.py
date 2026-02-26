from django.contrib import admin
from django.urls import path, include
from rest_framework.authtoken import views as token_views
from django.shortcuts import redirect

urlpatterns = [
    path('admin/',   admin.site.urls),


    # e) Token Auth — obtener token con usuario/contraseña
    path('api-token-auth/', token_views.obtain_auth_token, name='api_token_auth'),

    # Apps
    path('api/platos/', include('platos.urls')),
    path('api/meseros/', include('meseros.urls')),
    path('api/pedidos/', include('pedido.urls')),
    path('api/comensales/', include('comensales.urls')),

    # Raíz → platos
    path('', lambda req: redirect('/platos/'), name='home'),
]
