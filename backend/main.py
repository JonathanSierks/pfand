import os

import psycopg
from fastapi import FastAPI

app = FastAPI(title="PFAND API")

database_url = os.environ["DATABASE_URL"]


@app.get("/health")
def health_check():
    with psycopg.connect(database_url) as connection:
        result = connection.execute("SELECT 1").fetchone()
    database_ok = result[0] == 1
    return {"status": "ok", "database_ok": database_ok}
