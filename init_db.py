from src.database import engine, Base, SessionLocal
from src.models import User, Profile, Post, Course, Student

def init_database():
    print("Запуск створення таблиць у test.db...")
    # Цей рядок автоматично знаходить всі класи в models.py і створює під них таблиці в SQLite
    Base.metadata.create_all(bind=engine)
    
    # Відкриваємо сесію (з'єднання) з базою
    session = SessionLocal()
    
    try:
        # Перевіряємо, чи база вже має дані, щоб не дублювати їх при повторному запуску
        if session.query(User).first() is not None:
            print("База даних вже заповнена.")
            return

        print("Додавання тестових записів у базу даних...")
        
        # 1. Тест зв'язку "Один до одного"
        user_john = User(username="john_doe")
        profile_john = Profile(bio="Студент 2-го курсу, вивчаю системний аналіз", user=user_john)
        
        # 2. Тест зв'язку "Багато до одного" (створюємо пост для цього ж юзера)
        post_1 = Post(title="Мій перший пост", content="Сьогодні я розібрався з SQLAlchemy ORM!", author=user_john)
        
        # 3. Тест зв'язку "Багато до багатьох"
        course_python = Course(title="Програмування на Python")
        course_math = Course(title="Дискретна математика")
        
        # Студент записується відразу на два курси
        student_alice = Student(name="Аліса", courses=[course_python, course_math])
        
        # Додаємо всі створені об'єкти в чергу на запис
        session.add_all([user_john, profile_john, post_1, course_python, course_math, student_alice])
        
        # Фіксуємо зміни в базі даних (commit)
        session.commit()
        print("Усі таблиці створено, тестові дані успішно записано!")
        
    except Exception as e:
        session.rollback()  # Якщо сталася помилка, скасовуємо зміни
        print(f"Помилка під час ініціалізації БД: {e}")
    finally:
        session.close()  # Обов'язково закриваємо з'єднання

if __name__ == "__main__":
    init_database()