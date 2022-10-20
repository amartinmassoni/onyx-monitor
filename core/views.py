from django.shortcuts import render
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
import time
import pprint
import json
import tempfile
from .models import Comportamientos, Resultado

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
    pprint.pprint( json.loads( request.body ), stream = f )
    f.close()
    return HttpResponse( "OK" )

@login_required
def search( request ):
    datos = [ "<html>", "<head>", "<title>Search result</title>", "</head>", "<body>", ]
    datos.append( "<p>Logged in as user %s</p>" % request.user )
    datos.append( "<ul>" )
    for res in Resultado.objects.all():
        datos.append( "<li>" )
        datos.append( res.texto )
        datos.append( "</li>" )
    datos.append( "</ul>" )
    datos.append( "</body>" )
    datos.append( "</html>" )
    return HttpResponse( "\n".join( datos ) )

def whatismyip( request ):
    remote_addr = request.META.get( 'HTTP_X_FORWARDED_FOR', request.META.get( 'REMOTE_ADDR', '<not found>' ) )
    return HttpResponse( remote_addr + "\n", content_type = "text/plain" )
