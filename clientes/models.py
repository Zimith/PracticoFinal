from django.db import models

class Cliente(models.Model):
    nombre = models.CharField('Nombre', max_length=100)
    apellido = models.CharField('Apellido', max_length=100)
    numero_documento = models.CharField('N° Documento', max_length=50, unique=True)
    email = models.EmailField('Email', blank=True, null=True)
    telefono = models.CharField('Teléfono', max_length=30, blank=True, null=True)
    direccion = models.CharField('Dirección', max_length=255, blank=True, null=True)

    class Meta:
        ordering = ['apellido', 'nombre']
        verbose_name = 'Cliente'
        verbose_name_plural = 'Clientes'
        indexes = [
            models.Index(fields=['numero_documento']),
            models.Index(fields=['apellido', 'nombre']),
        ]

    def __str__(self):
        return f"{self.apellido}, {self.nombre} ({self.numero_documento})"