from django.contrib import admin
from .models import Producto, Orden, Venta

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio')

@admin.register(Orden)
class OrdenAdmin(admin.ModelAdmin):
    list_display = ('id', 'tipo_pago', 'fecha_hora', 'total')
    readonly_fields = ('fecha_hora',)
    
    def total(self, obj):
        return obj.total()
    total.short_description = 'Total'

@admin.register(Venta)
class VentaAdmin(admin.ModelAdmin):
    list_display = ('producto', 'cantidad', 'precio_unitario')