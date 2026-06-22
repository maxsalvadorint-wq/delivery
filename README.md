# DELIVERY

Plataforma web para descubrimiento de restaurantes, cartas digitales y gestión de pedidos.

## Objetivo

Ayudar a los restaurantes a aumentar sus ventas mediante una plataforma moderna, rápida y optimizada para SEO.

## MVP

La primera versión permitirá:

- Registro e inicio de sesión.
- Gestión de restaurantes.
- Gestión de productos.
- Cartas digitales.
- Gestión de pedidos.
- Panel de administración.
- SEO local.

## Arquitectura

Frontend:

- Next.js
- React
- TypeScript
- Tailwind CSS
- Shadcn/UI

Backend:

- FastAPI
- Python
- SQLAlchemy
- Alembic

Base de datos:

- PostgreSQL

Cache:

- Redis

Infraestructura:

- Docker
- Nginx

## Estructura del Proyecto

```text
DELIVERY/
  frontend/
  backend/
  docs/
    project/
    database/
    apis/
    components/
    security/
    seo/
    tasks/
```

## Seguridad

- JWT
- Refresh tokens
- Argon2
- HTTPS
- Rate limiting
- Roles y permisos

## SEO

- URLs amigables
- Sitemap
- Robots.txt
- Datos estructurados
- SEO local

## Estado del Proyecto

Fase actual:

- Planificación completada.
- Preparación del entorno de desarrollo en progreso.

Próxima fase:

- Completar endpoints del MVP.
- Construir pantallas principales en Next.js.
- Agregar migraciones Alembic.
