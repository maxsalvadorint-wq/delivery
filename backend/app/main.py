from fastapi import FastAPI
from sqlalchemy import text

from app.db.database import engine

app = FastAPI(
    title="Delivery API",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "API funcionando correctamente"
    }


@app.get("/db-test")
def db_test():

    with engine.connect() as connection:

        result = connection.execute(
            text("SELECT 1")
        )

        return {
            "database": "conectada",
            "resultado": result.scalar()
        }