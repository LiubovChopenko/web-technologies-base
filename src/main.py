from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from src.routes import router

app = FastAPI(title="Лабораторна робота №2")

# Підключаємо статику (CSS)
app.mount("/static", StaticFiles(directory="src/static"), name="static")

# Підключаємо маршрути
app.include_router(router)
