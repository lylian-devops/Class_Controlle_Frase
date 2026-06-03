from fastapi import FastAPI
from router_frasi import router as router_frasi

app = FastAPI(
    title="API Controllore Frasi",
    version="1.0.0"
)

app.include_router(router_frasi)

@app.get("/")
def home():
    return {"messaggio": "API attiva. Vai su /docs per testare gli endpoint."}
