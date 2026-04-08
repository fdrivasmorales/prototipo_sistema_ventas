from django.db import models
from django.utils import timezone

class Evento(models.Model):
    nombre = models.CharField(max_length=100)
    fecha = models.DateField(auto_now_add=True)
    activo = models.BooleanField(default=True)
    
    def total(self):
        return sum([orden.total() for orden in self.orden_set.all()])
    
    def __str__(self):
        return f"{self.nombre} - {self.fecha}"


class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    
    def __str__(self):
        return self.nombre


class Orden(models.Model):
    PAGO_CHOICES = [
        ('efectivo', 'Efectivo'),
        ('tarjeta', 'Tarjeta'),
    ]
    
    evento = models.ForeignKey(Evento, on_delete=models.CASCADE)
    tipo_pago = models.CharField(max_length=10, choices=PAGO_CHOICES)
    fecha_hora = models.DateTimeField(auto_now_add=True)
    
    def total(self):
        return sum([item.total() for item in self.venta_set.all()])
    
    def __str__(self):
        return f"Orden {self.id} - {self.fecha_hora}"


class Venta(models.Model):
    orden = models.ForeignKey(Orden, on_delete=models.CASCADE)
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    cantidad = models.PositiveIntegerField()
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    
    def total(self):
        return self.precio_unitario * self.cantidad
    
    def __str__(self):
        return f"{self.cantidad}x {self.producto.nombre}"