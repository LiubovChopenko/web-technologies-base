from src.schemas import UserSubmission

def handle_submission(data: UserSubmission):
    # Повертаємо повідомлення про успішне отримання даних
    return {"message": f"Received data for {data.name}"}