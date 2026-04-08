from django.shortcuts import render, redirect
from django.views.decorators.http import require_http_methods
from .models import Producto, Evento, Orden, Venta
import json
from django.http import JsonResponse

def registro_venta(request):
    productos = Producto.objects.all()
    
    # Obtener el evento activo
    evento_activo = Evento.objects.filter(activo=True).first()
    
    if request.method == 'POST':
        if not evento_activo:
            return JsonResponse({'status': 'error', 'message': 'No hay evento activo'}, status=400)
        
        # Recibir los items del carrito como JSON
        data = json.loads(request.body)
        items = data.get('items', [])
        tipo_pago = data.get('tipo_pago')
        
        if items and tipo_pago:
            # Crear la orden en el evento activo
            orden = Orden.objects.create(
                evento=evento_activo,
                tipo_pago=tipo_pago
            )
            
            # Crear los items de la orden
            for item in items:
                producto = Producto.objects.get(id=item['producto_id'])
                Venta.objects.create(
                    orden=orden,
                    producto=producto,
                    cantidad=item['cantidad'],
                    precio_unitario=producto.precio
                )
            
            return JsonResponse({'status': 'ok'})
        return JsonResponse({'status': 'error'}, status=400)
    
    # Calcular el total del evento activo
    if evento_activo:
        total = evento_activo.total()
        ordenes = evento_activo.orden_set.all().order_by('-fecha_hora')[:20]
    else:
        total = 0
        ordenes = []
    
    context = {
        'productos': productos,
        'ordenes': ordenes,
        'total': total,
        'evento_activo': evento_activo,
    }
    
    return render(request, 'ventas/registro.html', context)


def crear_evento(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        
        # Cerrar evento anterior si existe
        Evento.objects.filter(activo=True).update(activo=False)
        
        # Crear nuevo evento
        evento = Evento.objects.create(nombre=nombre, activo=True)
        
        return redirect('registro_venta')
    
    eventos = Evento.objects.all().order_by('-fecha')
    context = {'eventos': eventos}
    return render(request, 'ventas/crear_evento.html', context)


def cerrar_evento(request):
    evento = Evento.objects.filter(activo=True).first()
    if evento:
        evento.activo = False
        evento.save()
    return redirect('registro_venta')

def editar_evento(request, evento_id):
    evento = Evento.objects.get(id=evento_id)
    
    if request.method == 'POST':
        evento.nombre = request.POST.get('nombre')
        evento.save()
        return redirect('crear_evento')
    
    context = {'evento': evento}
    return render(request, 'ventas/editar_evento.html', context)


def eliminar_evento(request, evento_id):
    evento = Evento.objects.get(id=evento_id)
    
    if request.method == 'POST':
        evento.delete()
        return redirect('crear_evento')
    
    context = {'evento': evento}
    return render(request, 'ventas/confirmar_eliminar.html', context)