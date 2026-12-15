from fastapi import FastAPI, Depends

from app.routers.user import router as user_router
from app.routers.auth import router as auth_router

from app.core.dependencies import get_current_user
from app.models.user import User


app = FastAPI(
    title="Second Brain API",
    version="1.0.0",
)

app.include_router(user_router)
app.include_router(auth_router)


@app.get("/test-auth")
def test_authentication(
    current_user: User = Depends(get_current_user)
):
    return {
        "message": "Authentication successful!",
        "user_id": str(current_user.id),
        "name": current_user.name,
        "email": current_user.email
    }