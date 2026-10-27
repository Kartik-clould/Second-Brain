
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.database import get_db
from app.crud.user import get_user_by_email, create_user
from app.schemas.user import UserCreate
from app.utils.security import hash_password

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/by-email")
def read_user_by_email(
    email: str,
    db: Session = Depends(get_db),
):
    user = get_user_by_email(db, email)

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found",
        )

    return {
        "id": str(user.id),
        "name": user.name,
        "email": user.email,
    }


@router.post("/")
def register_user(
    user_data: UserCreate,
    db: Session = Depends(get_db),
):
    existing_user = get_user_by_email(db, user_data.email)

    if existing_user:
        raise HTTPException(
            status_code=409,
            detail="Email already registered",
        )

    hashed_password = hash_password(user_data.password)

    try:
        user = create_user(
            db=db,
            name=user_data.name,
            email=user_data.email,
            hashed_password=hashed_password,
        )
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Email already registered",
        )

    return {
        "message": "User created successfully",
        "id": str(user.id),
        "name": user.name,
        "email": user.email,
    }
