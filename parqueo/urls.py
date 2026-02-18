from django.urls import path
from . import views

urlpatterns = [
    path('entrada/', views.registrar_entrada, name='registrar_entrada'),         # Para operadores
    path('salida/<int:vehiculo_id>/', views.registrar_salida, name='registrar_salida'),  # Para operadores
    path('operador/', views.panel_operador, name='panel_operador'),               # Panel de operador
    path('mensualidad/', views.panel_mensualidad, name='panel_mensualidad'),     # Panel de contabilidad
    path('admin_parqueo/', views.panel_administrador, name='panel_administrador'),  # Panel administrador
]
