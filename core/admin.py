from django.contrib import admin

# Register your models here.

from .models import Comportamientos, Resultado

class ComportamientoAdmin( admin.ModelAdmin ):
    list_display = ( 'status', 'activo', 'texto' )

class ResultadoAdmin( admin.ModelAdmin ):
    list_display = ( 'orden', 'texto', 'direccion' )

admin.site.register( Comportamientos, ComportamientoAdmin )
admin.site.register( Resultado, ResultadoAdmin )

