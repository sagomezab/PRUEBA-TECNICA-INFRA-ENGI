# Prueba Técnica 

## Descripción

Aplicación backend desarrollada en Django REST Framework para la gestión de productos y órdenes.

La solución implementa:

- CRUD completo
- Arquitectura multitenant
- Persistencia relacional con MySQL
- Auditoría usando Redis
- Contenedorización con Docker
- Pipeline CI/CD con GitHub Actions
- Manifiesto Kubernetes básico

---

# Tecnologías utilizadas

- Python 3.12
- Django
- Django REST Framework
- MySQL 8
- Redis
- Docker
- Docker Compose
- GitHub Actions
- Kubernetes

---

# Arquitectura

La solución está compuesta por:

- Django App
- MySQL Database
- Redis Cache / Auditoría

---

# Parte 1 - Desarrollo Backend

## Funcionalidades implementadas

### CRUD completo

Se implementó CRUD para:

- Productos
- Órdenes
- Tenants

---

## Persistencia relacional

Se utilizó MySQL como base de datos relacional principal.

---

## Multitenancy

La aplicación soporta multitenancy mediante separación lógica utilizando tenants.

Ejemplo:

```http
GET /api/productos/?tenant=tenant_a
```

---

## Filtros avanzados

### Filtrar productos por tenant

```http
GET /api/productos/?tenant=tenant_a
```

### Filtrar productos por precio mínimo

```http
GET /api/productos/?precio_min=1000000
```

---

## Validaciones de negocio

Se implementaron validaciones básicas.

Ejemplo:

```json
{
  "precio": [
    "El precio debe ser mayor a cero."
  ]
}
```

---

## Redis como base de datos no relacional

Redis se utiliza para almacenar eventos de auditoría.

Endpoint:

```http
GET /api/productos/1/auditoria/
```

Ejemplo respuesta:

```json
{
  "producto_id": "1",
  "eventos": [
    "Producto consultado por primera vez"
  ],
  "mensaje": "Auditoría almacenada en Redis"
}
```

---

## Carga de datos desde JSON

Se implementó un comando personalizado para cargar información desde `data.json`.

Comando:

```bash
python manage.py load_data
```

---

# Parte 2 - Contenedorización

## Dockerfile

Se construyó una imagen Docker basada en Python 3.12 Slim.

Incluye:

- Instalación dependencias
- Variables entorno
- Puerto 8000
- Optimización básica

---

## Docker Compose

Servicios incluidos:

- web
- db
- redis

Características:

- Networking
- Variables entorno
- Dependencias entre servicios
- Persistencia

---

# Parte 3 - CI/CD

## GitHub Actions

Se configuró pipeline automático en:

```text
.github/workflows/ci.yml
```

---

## El pipeline ejecuta:

### Instalación dependencias

```bash
pip install -r requirements.txt
```

### Linting

```bash
flake8 .
```

### Pruebas unitarias

```bash
python manage.py test
```

### Construcción Docker

```bash
docker build -t prueba-infra-ey .
```

---

# Parte 4 - Infraestructura y Operaciones

## Kubernetes

Se creó manifiesto básico:

```text
k8s-deployment.yaml
```

Incluye:

- Deployment
- Service
- Réplicas
- Variables entorno

---

## Escalamiento horizontal

La aplicación puede escalar horizontalmente incrementando las réplicas del Deployment.

Ejemplo:

```yaml
replicas: 5
```

---

## Comandos Linux útiles

### Ver procesos

```bash
ps aux
```

### Ver uso CPU/Memoria

```bash
top
```

### Ver puertos

```bash
netstat -tulnp
```

### Ver espacio disco

```bash
df -h
```

### Ver logs Docker

```bash
docker logs django_app
```

### Ver contenedores activos

```bash
docker ps
```

### Acceder contenedor

```bash
docker exec -it django_app sh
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

# Instalación local

## 1. Clonar repositorio

```bash
git clone <repo>
cd prueba-infra-ey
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

## 4. Cargar datos iniciales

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

---

## Órdenes

```http
GET /api/ordenes/
POST /api/ordenes/
```

---

## Auditoría Redis

```http
GET /api/productos/{id}/auditoria/
```

---

# Pruebas realizadas

## CRUD

- GET
- POST
- PATCH
- DELETE

---

## Filtros

- Tenant
- Precio mínimo

---

## Redis

- Persistencia auditoría
- Consulta desde Redis

---

## Docker

- Build imagen
- Networking
- Comunicación entre contenedores

---

## CI/CD

- Pipeline GitHub Actions ejecutándose correctamente

---

# Evidencias

## DOCKER
![Docker](Imagenes/DockerFuncionando.png)

## CRUD
GET
![CRUD](Imagenes/GetFuncionando.png)
POST
![CRUD](Imagenes/PostFuncionando.png)
PATCH
![CRUD](Imagenes/PatchFuncionando.png)
DELETE
![CRUD](Imagenes/DeleteFuncionando.png)

## Multitenancy
![MULTI](Imagenes/Multitenancy.png)

## REDIS
![REDIS](Imagenes/Redis.png)

## SWAGGER
![SWA](Imagenes/Swagger.png)

## GIT HUB ACTIONS EXITOSO
![GIT](Imagenes/GitHub%20Actions.png)

# Estructura proyecto

```bash
project/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── api/
├── core/
├── data.json
├── Dockerfile
├── docker-compose.yml
├── k8s-deployment.yaml
├── requirements.txt
├── README.md
└── manage.py
```

---

# Autor

Daniel Santiago Gómez Zabala