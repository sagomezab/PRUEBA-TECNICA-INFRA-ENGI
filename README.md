# Prueba Técnica - Backend Django + Docker + Redis + MySQL

## Descripción

Proyecto desarrollado en Django REST Framework para la gestión de productos y órdenes, implementando arquitectura multitenant, persistencia relacional con MySQL y auditoría utilizando Redis como base de datos no relacional.

La solución se encuentra completamente contenedorizada utilizando Docker y Docker Compose.

---

# Tecnologías utilizadas

- Python 3.12
- Django
- Django REST Framework
- MySQL 8
- Redis
- Docker
- Docker Compose

---

# Arquitectura

La aplicación está compuesta por tres servicios:

- Django App
- MySQL Database
- Redis Cache / Auditoría

---

# Requerimientos implementados

## Parte 1 - Backend

### CRUD completo

Se implementaron operaciones CRUD para:

- Productos
- Órdenes

### Persistencia relacional

Se utilizó MySQL como base de datos relacional principal.

### Multitenancy

Se implementó separación lógica por tenant utilizando relaciones entre entidades.

Ejemplo:

```http
GET /api/productos/?tenant=tenant_a
```

### Filtros avanzados

Filtro por tenant:

```http
GET /api/productos/?tenant=tenant_a
```

Filtro por precio:

```http
GET /api/productos/?precio_min=1000000
```

### Validaciones de negocio

Se implementaron validaciones básicas sobre el precio de productos.

Ejemplo:

```json
{
  "precio": [
    "El precio debe ser mayor a cero."
  ]
}
```

### Base de datos no relacional

Se utilizó Redis para almacenar eventos de auditoría de productos.

Endpoint:

```http
GET /api/productos/1/auditoria/
```

### Carga de datos iniciales

Se implementó un comando personalizado de Django para cargar información desde `data.json`.

Comando:

```bash
python manage.py load_data
```

---

# Parte 2 - Contenedorización

## Dockerfile

Se construyó una imagen basada en Python 3.12 Slim.

Incluye:

- Instalación de dependencias
- Variables de entorno
- Exposición del puerto 8000

## Docker Compose

Se definieron los siguientes servicios:

- web
- db
- redis

Incluye:

- Networking
- Variables de entorno
- Persistencia
- Dependencias entre servicios

---

# Estructura del proyecto

```bash
project/
│
├── api/
├── core/
├── data.json
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── manage.py
└── README.md
```

---

# Instalación local

## 1. Clonar repositorio

```bash
git clone <repo>
cd proyecto
```

---

## 2. Levantar contenedores

```bash
docker compose up --build
```

---

## 3. Ejecutar migraciones

```bash
docker exec -it django_app python manage.py migrate
```

---

## 4. Cargar datos

```bash
docker exec -it django_app python manage.py load_data
```

---

# Endpoints principales

## Productos

```http
GET /api/productos/
POST /api/productos/
PATCH /api/productos/{id}/
DELETE /api/productos/{id}/
```

## Órdenes

```http
GET /api/ordenes/
POST /api/ordenes/
```

## Auditoría Redis

```http
GET /api/productos/{id}/auditoria/
```

---

# Swagger

Documentación disponible en:

```http
http://localhost:8000/api/docs/
```

---

# Variables de entorno

Ejemplo:

```env
DB_NAME=infra_db
DB_USER=root
DB_PASSWORD=root_password
DB_HOST=db

REDIS_HOST=redis
```

---

# Validación Docker

## Ver contenedores activos

```bash
docker ps
```

## Acceder a MySQL

```bash
docker exec -it mysql_db mysql -u root -p
```

## Acceder a Redis

```bash
docker exec -it redis_cache redis-cli
```

---

# Autor

Daniel Santiago Gómez Zabala