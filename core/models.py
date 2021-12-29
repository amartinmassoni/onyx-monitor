from django.db import models

# Create your models here.

class Comportamientos( models.Model ):
    activo = models.BooleanField(default=False)
    status = models.IntegerField()
    texto = models.TextField()

