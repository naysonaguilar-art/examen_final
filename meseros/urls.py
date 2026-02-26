from django.urls import path
from . import views

urlpatterns = [
    # Vista HTML
    path('',                  views.MeseroListView.as_view(),    name='meseros_html_list'),
    # c) Serializer — todos los meseros
    path('list/',             views.MeseroListAPIView.as_view(), name='api_meseros_list'),
    # e) Editar mesero — PROTEGIDO con Token
    path('<int:pk>/editar/',  views.MeseroUpdateAPIView.as_view(), name='api_mesero_editar'),
]
