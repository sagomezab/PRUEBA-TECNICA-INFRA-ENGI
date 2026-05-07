from django.core.cache import cache

from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Producto, Orden, Tenant
from .serializers import (
    ProductoSerializer,
    OrdenSerializer,
    TenantSerializer
)


class ProductoViewSet(viewsets.ModelViewSet):

    serializer_class = ProductoSerializer

    def get_queryset(self):
        """
        FILTROS AVANZADOS:
        - Multitenant:
          /api/productos/?tenant=tenant_a

        - Filtro por precio:
          /api/productos/?precio_min=1000000
        """

        queryset = Producto.objects.all()

        tenant_id = self.request.query_params.get('tenant')

        precio_min = self.request.query_params.get('precio_min')

        # =========================
        # FILTRO MULTITENANT
        # =========================

        if tenant_id:
            queryset = queryset.filter(
                tenant__empresa_id=tenant_id
            )

        # =========================
        # FILTRO PRECIO
        # =========================

        if precio_min:
            queryset = queryset.filter(
                precio__gte=precio_min
            )

        return queryset

    @action(detail=True, methods=['get'])
    def auditoria(self, request, pk=None):
        """
        REQUERIMIENTO REDIS (No Relacional):
        Guarda eventos de auditoría en Redis.
        """

        cache_key = f'producto:{pk}:auditoria'

        eventos = cache.get(cache_key)

        if not eventos:

            eventos = [
                'Producto consultado por primera vez'
            ]

        else:

            eventos.append(
                'Producto consultado nuevamente'
            )

        cache.set(cache_key, eventos, timeout=3600)

        return Response({
            'producto_id': pk,
            'eventos': eventos,
            'mensaje': 'Auditoría almacenada en Redis'
        })


class OrdenViewSet(viewsets.ModelViewSet):

    queryset = Orden.objects.all()

    serializer_class = OrdenSerializer

    def get_queryset(self):
        """
        FILTRO MULTITENANT:
        /api/ordenes/?tenant=tenant_a
        """

        queryset = Orden.objects.all()

        tenant_id = self.request.query_params.get('tenant')

        if tenant_id:
            queryset = queryset.filter(
                tenant__empresa_id=tenant_id
            )

        return queryset


class TenantViewSet(viewsets.ModelViewSet):

    queryset = Tenant.objects.all()

    serializer_class = TenantSerializer