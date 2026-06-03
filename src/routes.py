from fastapi import APIRouter, Request
from src.config import templates
from src.schemas import MessageRequest
from src.schemas import UserSubmission
from src.services.form_handler import handle_submission

router = APIRouter()

@router.get("/profile")
def show_profile(request: Request):
    user_data = {
        "name": "Любов Чопенко",
        "email": "student@vntu.edu.ua",
        "bio": "Студентка ВНТУ, спеціальність Системний аналіз. Захоплююся волейболом та вивченням сучасних вебтехнологій.",
        "role": "Студент"
    }
    
    return templates.TemplateResponse(
        request=request,
        name="profile.html",
        context={"user": user_data}
    )

# Завдання 5: Обробка POST-запиту від JS Fetch API
@router.post("/api/message")
async def process_message(data: MessageRequest):
    return {
        "status": "success",
        "reply": f"Сервер успішно отримав текст: «{data.message}»"
    }

@router.post("/api/submit")
async def submit_form(data: UserSubmission):
    # Викликаємо функцію з form_handler.py
    service_result = handle_submission(data)
    
    # Повертаємо відповідь у форматі JSON
    return {"status": "success", "data": data}