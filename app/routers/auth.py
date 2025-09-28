from fastapi import APIRouter, Depends, Body
from sqlalchemy.orm import Session
from app.schemas.auth import LoginRequest, TokenResponse
from app.services.auth_service import login_user, login_google, register_user
from app.deps import get_db

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/login", response_model=TokenResponse)
def login(data: LoginRequest, db: Session = Depends(get_db)):
    return login_user(db, data)

@router.post("/google", response_model=TokenResponse)
def google_auth(idToken: str = Body(..., embed=True), db: Session = Depends(get_db)):
    return login_google(db, idToken)

@router.post("/register")
def register(email: str = Body(...), password: str = Body(...), name: str | None = None,
             address: str | None = None, phone: str | None = None, db: Session = Depends(get_db)):
    user = register_user(db, email=email, password=password, name=name, address=address, phone=phone)
    return {"id": user.id, "email": user.email, "name": user.name}
