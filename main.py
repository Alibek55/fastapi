# main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# CORS — HTML sahifa boshqa domen orqali API'ga ulanadigan bo'lsa ishlashi uchun
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Salom, bu FastAPI dan kelayotgan ma'lumot!"}

@app.get("/info")
def info():
    return {
        "project": "FastAPI + HTML",
        "author": "Sizning ismingiz",
        "status": "Ishlamoqda"
    }
