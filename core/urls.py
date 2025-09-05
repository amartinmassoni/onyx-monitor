from django.urls import path

from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('search/', views.search, name='search'),
    path('capture/', views.capture, name='capture'),
    path('whatismyip/', views.whatismyip, name='whatismyip'),
    path('genpass/', views.generate_passwords, name='generate_passwords'),
    path('wifi/', views.wifi_qr_code, name='wifi_qr_code'),
]

