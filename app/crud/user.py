from sqlalchemy import select #Used to build the query 
from sqlalchemy.orm import Session # Represents sqlachemy db session

from app.models.user import User #It is our model representing the user table

import uuid

def get_user_by_email(db: Session,email: str):
    statement = select(User).where(User.email == email)
    result = db.execute(statement)

    return result.scalar_one_or_none()


def create_user(db: Session, name: str, email: str, hashed_password: str):
    user = User(
        id = uuid.uuid4(),
        name= name,
        email=email,
        hashed_password=hashed_password,
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user