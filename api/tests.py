from django.test import TestCase

from .models import Tenant, Producto


class ProductoTestCase(TestCase):

    def setUp(self):

        tenant = Tenant.objects.create(
            nombre='Company A',
            empresa_id='tenant_a'
        )

        Producto.objects.create(
            nombre='Laptop',
            precio=4500000,
            tenant=tenant
        )

    def test_producto_creado(self):

        producto = Producto.objects.get(nombre='Laptop')

        self.assertEqual(
            producto.precio,
            4500000
        )

    def test_producto_tiene_tenant(self):

        producto = Producto.objects.get(nombre='Laptop')

        self.assertEqual(
            producto.tenant.empresa_id,
            'tenant_a'
        )