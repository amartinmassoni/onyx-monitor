from django.shortcuts import render
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
import time
import pprint
import json
import tempfile
import random
import qrcode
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

def generate_passwords( request ):
    PASSWORDS_TO_GENERATE = 20
    word_list = [ word.strip() for word in open( "/home/onyxmonitor/onyxmonitor/random_word_list.txt" ) ]
    separators = [ c for c in "._-+*/$%&=?!" ]
    datos = [ "<html>", "<head>", "<title>Proposed passwords</title>", "</head>", "<body>", ]
    datos.append( "<p>Word list obtained from http://www.mieliestronk.com/wordlist.html </p>" )
    datos.append( "<p>Password proposals:</p>" )
    for ( item1, item2 ) in zip( random.choices( word_list, k = PASSWORDS_TO_GENERATE ), random.choices( word_list, k = PASSWORDS_TO_GENERATE ) ):
        sep1 = random.choice( separators )
        sep2 = random.choice( separators )
        num1 = int( random.uniform( 0, 10000 ) )
        datos.append( "%s%s%s%s%04d<br>" % ( item1, sep1, item2, sep2, num1 ) )
    datos.append( "</body>" )
    datos.append( "</html>" )
    return HttpResponse( "\n".join( datos ) )

def wifi_qr_code( request ):
    if 'ssid' in request.GET and 'password' in request.GET:
        ssid = request.GET['ssid']
        password = request.GET['password']
        clave_wifi = f"WIFI:S:%s;T:WPA;P:%s;;" % (ssid, password)
        qrcode.make(clave_wifi).save('/tmp/clave_wifi.png', scale=5)
        return HttpResponse(open('/tmp/clave_wifi.png', 'rb').read(), content_type="image/png")
    else:
        return HttpResponse( "Need to provide parameters ssid and password" )

