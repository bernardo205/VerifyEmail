from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr #EmailStr para validação extra
from email_checker import verificar_email

app = FastAPI (title="Email Verifier API",description="Verifica se um email e valido e pode recerber mensagens",version="1.0.0")

#Modelo do corpo da requisisçao

class EmailRequest(BaseModel):
    email: str

@app.post("/verify-email")
def verify_email(data:EmailRequest):
    resultado = verificar_email(data.email.strip())
    return resultado


