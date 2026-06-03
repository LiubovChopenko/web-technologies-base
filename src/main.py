from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from src.routes import router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Лабораторна робота №4")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Підключаємо статику (CSS)
app.mount("/static", StaticFiles(directory="src/static"), name="static")

# Підключаємо маршрути
app.include_router(router)
