from django.shortcuts import render
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
import time
import pprint
import tempfile
from .models import Comportamientos

# Create your views here.

def index( request ):
    comp = Comportamientos.objects.filter( activo = True )[ 0 ]
    return HttpResponse( comp.texto, status = comp.status )

@csrf_exempt
def capture( request ):
    handle, filename = tempfile.mkstemp( dir = '/tmp', text = True, prefix = 'capture' )
    f = open( filename, 'w' )
    f.write( request.method )
    f.write( '\n' )
    f.write( pprint.pformat( request.body ) )
    f.close()
    return HttpResponse( "OK" )

