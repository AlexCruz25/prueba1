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
        # Si llega algo que no es JSON válido
        return {"status": "ok"}

    if data.get("type") == "test":
        print("💡 Evento de prueba recibido")
        return {"status": "ok"}  # Devuelve 200

    print("\n🧾 Notificación real recibida:")
    print(json.dumps(data, indent=4, ensure_ascii=False))
    return {"status": "ok"}


@app.get("/")
def root():
    return {"message": "Servidor de Webhook funcionando ✅"}
