from fastapi import APIRouter
from models.auth_schema import RegisterSchema, LoginSchema, ResetPasswordSchema
from services.auth_services import register_user, login_user, forgot_password, reset_password

router = APIRouter(prefix="/api/v1/auth", tags=["Auth"])


@router.post("/register")
def register(user: RegisterSchema):
    return register_user(user)


@router.post("/login")
def login(data: LoginSchema):
    return login_user(data)


@router.post("/forgot-password")
def forgot(email: str):
    return forgot_password(email)


@router.post("/reset-password")
def reset(data: ResetPasswordSchema):
    return reset_password(data)