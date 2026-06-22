"""
========================================
DELIVERY API - MAIN ENTRY POINT
========================================

Este archivo inicializa la aplicación FastAPI,
configura middlewares, registra routers y expone
endpoints base del sistema DELIVERY.

Arquitectura:
Frontend (Next.js) → FastAPI → PostgreSQL (Docker)

========================================
"""

# =========================
# IMPORTS
# =========================
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Routers del sistema
from app.api.v1.auth import router as auth_router
from app.api.v1.orders import router as orders_router
from app.api.v1.products import router as products_router
from app.api.v1.restaurants import router as restaurants_router


# =========================
# APP INITIALIZATION
# =========================
"""
Se crea la instancia principal de FastAPI.
Aquí se define el nombre y versión del sistema.
"""
app = FastAPI(
    title="Delivery API",
    version="1.0.0",
)


# =========================
# CORS CONFIGURATION
# =========================
"""
Permite la comunicación entre frontend (Next.js / React)
y backend (FastAPI) desde diferentes puertos.
"""
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# =========================
# ROOT ENDPOINT
# =========================
"""
Endpoint base para verificar que la API está activa.
"""
@app.get("/")
def home():
    return {
        "message": "API funcionando correctamente 🚀"
    }


# =========================
# DATABASE TEST ENDPOINT
# =========================
"""
Endpoint de prueba para validar conexión con PostgreSQL.
"""
@app.get("/db-test")
def db_test():
    from sqlalchemy import text
    from app.db.database import engine

    # Ejecuta una consulta simple en la base de datos
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        return {
            "database": "conectada",
            "resultado": result.scalar()
        }


# =========================
# ROUTER REGISTRATION
# =========================
"""
Se registran los módulos principales del sistema:
- Auth: autenticación
- Restaurants: gestión de restaurantes
- Products: productos del menú
- Orders: sistema de pedidos
"""

app.include_router(
    auth_router,
    prefix="/api/v1",
    tags=["Auth"]
)

app.include_router(
    restaurants_router,
    prefix="/api/v1",
    tags=["Restaurants"]
)

app.include_router(
    products_router,
    prefix="/api/v1",
    tags=["Products"]
)

app.include_router(
    orders_router,
    prefix="/api/v1",
    tags=["Orders"]
)