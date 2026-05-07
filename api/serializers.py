from rest_framework import serializers
from .models import Producto, Orden, Tenant

class TenantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tenant
        fields = '__all__'

class ProductoSerializer(serializers.ModelSerializer):
    # Esto permite ver el nombre del tenant en lugar de solo el ID
    tenant_nombre = serializers.ReadOnlyField(source='tenant.nombre')

    class Meta:
        model = Producto
        fields = ['id', 'nombre', 'precio', 'tenant', 'tenant_nombre']

class OrdenSerializer(serializers.ModelSerializer):
    class Meta:
        model = Orden
        fields = '__all__'