from django.db import models

class Tenant(models.Model):
    nombre = models.CharField(max_length=100)
    empresa_id = models.CharField(max_length=50, unique=True) 

    def __str__(self):
        return self.nombre

class Producto(models.Model):
    nombre = models.CharField(max_length=255)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    tenant = models.ForeignKey(Tenant, on_delete=models.CASCADE)

    def __str__(self):
        return self.nombre

class Orden(models.Model):
    fecha = models.DateTimeField(auto_now_add=True)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    tenant = models.ForeignKey(Tenant, on_delete=models.CASCADE)