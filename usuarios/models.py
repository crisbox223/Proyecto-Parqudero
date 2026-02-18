from django.contrib.auth.models import AbstractUser
from django.db import models


class Usuario(AbstractUser):

    ROL_CHOICES = [
        ('operador', 'Operador'),
        ('contabilidad', 'Contabilidad'),
        ('administrador', 'Administrador'),
    ]

    rol = models.CharField(
        max_length=20,
        choices=ROL_CHOICES,
        default='operador'
    )

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

        from django.contrib.auth.models import Group

        # Limpiamos grupos anteriores controlados por rol
        self.groups.clear()

        if self.rol == 'contabilidad':
            grupo, created = Group.objects.get_or_create(name='Contabilidad')
            self.groups.add(grupo)

        elif self.rol == 'administrador':
            grupo, created = Group.objects.get_or_create(name='Administrador')
            self.groups.add(grupo)
