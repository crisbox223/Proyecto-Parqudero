from django.contrib import admin
from .models import Vehiculo
from .models import Vehiculo, Mensualidad



@admin.register(Vehiculo)
class VehiculoAdmin(admin.ModelAdmin):
    list_display = ('placa', 'tipo', 'hora_entrada', 'hora_salida', 'valor_formateado', 'activo')
    list_filter = ('tipo', 'activo')
    search_fields = ('placa',)

@admin.register(Mensualidad)
class MensualidadAdmin(admin.ModelAdmin):
    list_display = ( 'fecha_inicio', 'fecha_vencimiento', 'activa')
    list_filter = ('activa',)


