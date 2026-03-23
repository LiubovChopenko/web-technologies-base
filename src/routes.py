from fastapi import APIRouter, Request
from src.config import templates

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