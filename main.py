from fastapi import FastAPI, Request
from dotenv import load_dotenv
import os
import json

# Cargar variables del .env
load_dotenv()
access_token = os.getenv("MP_ACCESS_TOKEN")

app = FastAPI()

@app.post("/webhook")
async def receive_webhook(request: Request):
    try:
        data = await request.json()
    except Exception:
        return {"status": "ok"}  # Devuelve 200 incluso si no es JSON válido

    if data.get("type") == "test":
        print("💡 Evento de prueba recibido, ignorando")
        return {"status": "ok"}  # Devuelve 200

    # Eventos reales
    print("\n🧾 Notificación real recibida:")
    print(json.dumps(data, indent=4, ensure_ascii=False))
    return {"status": "ok"}


@app.get("/")
def root():
    return {"message": "Servidor de Webhook funcionando ✅"}
