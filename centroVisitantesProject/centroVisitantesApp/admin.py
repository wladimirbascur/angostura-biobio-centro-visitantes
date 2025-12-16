from django.contrib import admin
from .models import Usuario, Area, Reserva, Contacto

# Register your models here.

@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    list_display = ['user', 'telefono', 'ciudad', 'fecha_registro']
    search_fields = ['user__username', 'user__email', 'telefono']


@admin.register(Area)
class AreaAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'capacidad', 'activa']
    list_filter = ['activa']
    search_fields = ['nombre']


@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = ['codigo', 'usuario', 'area', 'fecha', 'hora', 'personas', 'estado']
    list_filter = ['estado', 'fecha', 'area']
    search_fields = ['codigo', 'usuario__user__username']
    date_hierarchy = 'fecha'


@admin.register(Contacto)
class ContactoAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'email', 'fecha', 'leido']
    list_filter = ['leido', 'fecha']
    search_fields = ['nombre', 'email', 'mensaje']
