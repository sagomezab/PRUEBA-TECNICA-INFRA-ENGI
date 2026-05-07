import json

from django.core.management.base import BaseCommand

from api.models import (
    Tenant,
    Producto,
    Orden
)


class Command(BaseCommand):

    help = 'Carga datos desde data.json'

    def handle(self, *args, **kwargs):

        with open('data.json', 'r', encoding='utf-8') as file:
            data = json.load(file)

        tenants_map = {}

        # ==================================================
        # TENANTS
        # ==================================================

        for tenant_data in data['tenants']:

            tenant, created = Tenant.objects.update_or_create(
                empresa_id=tenant_data['id'],
                defaults={
                    'nombre': tenant_data['name']
                }
            )

            tenants_map[tenant_data['id']] = tenant

        self.stdout.write(
            self.style.SUCCESS('Tenants cargados')
        )

        # ==================================================
        # PRODUCTOS
        # ==================================================

        for product_data in data['products']:

            tenant = tenants_map.get(product_data['tenant_id'])

            Producto.objects.update_or_create(
                id=product_data['id'],
                defaults={
                    'nombre': product_data['name'],
                    'precio': product_data['price'],
                    'tenant': tenant
                }
            )

        self.stdout.write(
            self.style.SUCCESS('Productos cargados')
        )

        # ==================================================
        # ORDENES
        # ==================================================

        for order_data in data['orders']:

            tenant = tenants_map.get(order_data['tenant_id'])

            total = sum(
                item['quantity'] * item['unit_price']
                for item in order_data['items']
            )

            Orden.objects.update_or_create(
                id=order_data['id'],
                defaults={
                    'total': total,
                    'tenant': tenant
                }
            )

        self.stdout.write(
            self.style.SUCCESS('Ordenes cargadas')
        )

        # ==================================================
        # DELIVERIES
        # ==================================================

        if 'deliveries' in data:

            self.stdout.write(
                self.style.SUCCESS(
                    f"Deliveries encontradas: {len(data['deliveries'])}"
                )
            )

        # ==================================================
        # CUSTOMERS
        # ==================================================

        if 'customers' in data:

            self.stdout.write(
                self.style.SUCCESS(
                    f"Customers encontrados: {len(data['customers'])}"
                )
            )

        # ==================================================
        # INVENTORY MOVEMENTS
        # ==================================================

        if 'inventory_movements' in data:

            self.stdout.write(
                self.style.SUCCESS(
                    f"Movimientos de inventario encontrados: {len(data['inventory_movements'])}"
                )
            )

        self.stdout.write(
            self.style.SUCCESS(
                'Carga completa finalizada correctamente'
            )
        )