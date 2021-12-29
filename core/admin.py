from django.contrib import admin

# Register your models here.

from .models import Comportamientos

class ComportamientoAdmin( admin.ModelAdmin ):
    list_display = ( 'status', 'activo', 'texto' )

admin.site.register( Comportamientos, ComportamientoAdmin )

