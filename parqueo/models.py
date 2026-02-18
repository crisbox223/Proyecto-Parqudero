from django.db import models
from django.utils import timezone
from usuarios.models import Usuario

class Vehiculo(models.Model):

    TIPO_CHOICES = [
        ('moto', 'Moto'),
        ('carro', 'Carro'),
    ]

    placa = models.CharField(max_length=10)
    tipo = models.CharField(max_length=10, choices=TIPO_CHOICES)
    hora_entrada = models.DateTimeField(default=timezone.now)
    hora_salida = models.DateTimeField(null=True, blank=True)
    valor_pagado = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    activo = models.BooleanField(default=True)
    es_mensual = models.BooleanField(default=False)

    registrado_por = models.ForeignKey(
        Usuario,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    def calcular_valor(self):
        tarifas = {
            'moto': 4000,
            'carro': 6600,
        }

        if self.hora_salida:
            diferencia = self.hora_salida - self.hora_entrada
            horas = diferencia.total_seconds() / 3600
            return tarifas[self.tipo] if horas <= 1 else tarifas[self.tipo] * int(horas + 1)

        return 0

    def save(self, *args, **kwargs):
        if self.hora_salida:
            if self.es_mensual:
                self.valor_pagado = 0
            elif not self.valor_pagado:
                self.valor_pagado = self.calcular_valor()
            self.activo = False  # Solo marca inactivo si hay salida

        super().save(*args, **kwargs)

    def valor_formateado(self):
        if self.valor_pagado:
            return "$ {:,.0f}".format(self.valor_pagado).replace(",", ".")
        return "$ 0"

    def __str__(self):
        return f"{self.placa} - {self.tipo}"


class Mensualidad(models.Model):

    placa = models.CharField(max_length=10)
    fecha_inicio = models.DateField(default=timezone.now)
    fecha_vencimiento = models.DateField()
    activa = models.BooleanField(default=True)

    def esta_activa(self):
        return self.activa and self.fecha_vencimiento >= timezone.now().date()

    @classmethod
    def tiene_mensualidad_activa(cls, placa):
        mensualidad = cls.objects.filter(
            placa=placa.upper(),
            activa=True
        ).first()

        if mensualidad and mensualidad.esta_activa():
            return True

        return False

    def __str__(self):
        return f"{self.placa} - Vence: {self.fecha_vencimiento}"
