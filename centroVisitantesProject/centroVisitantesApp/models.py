from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator

# Create your models here.

class Usuario(models.Model):
    """Perfil extendido de usuario"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='perfil')
    telefono = models.CharField(max_length=20, verbose_name="Teléfono")
    direccion = models.CharField(max_length=200, blank=True, verbose_name="Dirección")
    ciudad = models.CharField(max_length=100, blank=True, verbose_name="Ciudad")
    fecha_registro = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Usuario"
        verbose_name_plural = "Usuarios"
    
    def __str__(self):
        return f"{self.user.get_full_name() or self.user.username}"


class Area(models.Model):
    """Áreas del centro de visitantes"""
    nombre = models.CharField(max_length=200, verbose_name="Nombre")
    descripcion = models.TextField(verbose_name="Descripción")
    capacidad = models.IntegerField(validators=[MinValueValidator(1)], verbose_name="Capacidad")
    activa = models.BooleanField(default=True, verbose_name="Activa")
    
    class Meta:
        verbose_name = "Área"
        verbose_name_plural = "Áreas"
    
    def __str__(self):
        return self.nombre


class Reserva(models.Model):
    """Reservas de visitantes"""
    ESTADOS = [
        ('pendiente', 'Pendiente'),
        ('confirmada', 'Confirmada'),
        ('cancelada', 'Cancelada'),
    ]
    
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, verbose_name="Usuario")
    area = models.ForeignKey(Area, on_delete=models.CASCADE, verbose_name="Área")
    fecha = models.DateField(verbose_name="Fecha")
    hora = models.TimeField(verbose_name="Hora")
    personas = models.IntegerField(validators=[MinValueValidator(1)], verbose_name="Personas")
    estado = models.CharField(max_length=20, choices=ESTADOS, default='pendiente', verbose_name="Estado")
    codigo = models.CharField(max_length=20, unique=True, verbose_name="Código")
    creada_en = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Reserva"
        verbose_name_plural = "Reservas"
        ordering = ['-fecha']
    
    def __str__(self):
        return f"{self.codigo} - {self.usuario} - {self.area}"


class Contacto(models.Model):
    """Mensajes de contacto"""
    nombre = models.CharField(max_length=100, verbose_name="Nombre")
    email = models.EmailField(verbose_name="Email")
    mensaje = models.TextField(verbose_name="Mensaje")
    fecha = models.DateTimeField(auto_now_add=True)
    leido = models.BooleanField(default=False, verbose_name="Leído")
    
    class Meta:
        verbose_name = "Contacto"
        verbose_name_plural = "Contactos"
        ordering = ['-fecha']
    
    def __str__(self):
        return f"{self.nombre} - {self.email}"
