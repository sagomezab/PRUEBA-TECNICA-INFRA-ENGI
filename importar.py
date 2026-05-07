import json
import os
import django

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from api.models import Producto, Tenant, Orden

def importar_todo():
    # El bloque try envuelve todo el proceso de lectura y carga
    try:
        with open('data.json', 'r', encoding='utf-8') as f:
            data = json.load(f)

        # 1. Importar Tenants DESDE EL JSON
        tenant_map = {}
        for t in data.get('tenants', []):
            obj, _ = Tenant.objects.get_or_create(
                empresa_id=t['id'],
                defaults={'nombre': t['name']}
            )
            tenant_map[t['id']] = obj
        print(f"✔ {len(tenant_map)} Tenants procesados.")

        # 2. Importar Productos
        productos_creados = 0
        for p in data.get('products', []):
            tenant_obj = tenant_map.get(p['tenant_id'])
            if tenant_obj:
                Producto.objects.get_or_create(
                    id=p['id'],
                    defaults={
                        'nombre': p['name'],
                        'precio': p['price'],
                        'tenant': tenant_obj
                    }
                )
                productos_creados += 1
        print(f"✔ {productos_creados} Productos importados.")

        # 3. Importar Órdenes
        ordenes_creadas = 0
        for o in data.get('orders', []):
            tenant_obj = tenant_map.get(o['tenant_id'])
            if tenant_obj:
                total_orden = sum(item['quantity'] * item['unit_price'] for item in o['items'])
                Orden.objects.get_or_create(
                    id=o['id'],
                    defaults={
                        'total': total_orden,
                        'tenant': tenant_obj
                    }
                )
                ordenes_creadas += 1
        print(f"✔ {ordenes_creadas} Órdenes importadas.")

    # ESTA ES LA PARTE QUE TE FALTABA O ESTABA MAL:
    except Exception as e:
        print(f"❌ Error durante la importación: {str(e)}")
    
    finally:
        print("🚀 Proceso de importación finalizado.")

if __name__ == "__main__":
    importar_todo()