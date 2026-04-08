from django.urls import path
from . import views

urlpatterns = [
    path('', views.registro_venta, name='registro_venta'),
    path('eventos/', views.crear_evento, name='crear_evento'),
    path('cerrar-evento/', views.cerrar_evento, name='cerrar_evento'),
    path('editar-evento/<int:evento_id>/', views.editar_evento, name='editar_evento'),
    path('eliminar-evento/<int:evento_id>/', views.eliminar_evento, name='eliminar_evento'),
]