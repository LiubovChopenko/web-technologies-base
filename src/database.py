from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Вказуємо, що база даних буде створюватися у файлі test.db в корені проєкту
DATABASE_URL = "sqlite:///./test.db"

# Створюємо двигун (engine) для роботи з SQLite
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# Створюємо фабрику сесій для виконання запитів (додавання, видалення записів)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Базовий клас, від якого ми будемо наслідувати наші таблиці (моделі) в models.py
Base = declarative_base()