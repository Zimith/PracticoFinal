from django.contrib import admin
from .models import Cliente

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('numero_documento', 'apellido', 'nombre', 'email', 'telefono')
    search_fields = ('numero_documento', 'apellido', 'nombre', 'email')
    list_per_page = 25