from app.database import SessionLocal
from app.crud.user import get_user_by_email

db = SessionLocal()

try:
    user = get_user_by_email(db,"test@example.com")

    if user:
        print("user Found: ",user.name, user.email)
    else:
        print("user not found")

finally:
    db.close()

    