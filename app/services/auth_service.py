from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.user import User
from app.schemas.auth import LoginRequest
from app.utils.security import verify_password, create_access_token, hash_password
from app.utils.firebase import verify_google_id_token

def login_user(db: Session, data: LoginRequest):
    user = db.query(User).filter_by(email=data.email).first()
    if not user or not user.password_hash or not verify_password(data.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Usuario o contraseña inválidos")
    token = create_access_token(user.id)
    return {"access_token": token, "user": {"id": user.id, "email": user.email, "name": user.name}}

def login_google(db: Session, id_token: str):
    decoded = verify_google_id_token(id_token)
    if not decoded:
        raise HTTPException(status_code=401, detail="Token de Google inválido")

    email = decoded.get("email")
    name = decoded.get("name")
    if not email:
        raise HTTPException(status_code=400, detail="Google no entregó email")

    user = db.query(User).filter_by(email=email).first()
    if not user:
        user = User(email=email, name=name, password_hash=None)
        db.add(user)
        db.commit()
        db.refresh(user)

    token = create_access_token(user.id)
    return {"access_token": token, "user": {"id": user.id, "email": user.email, "name": user.name}}

def register_user(db: Session, email: str, password: str, **kwargs):
    exists = db.query(User).filter_by(email=email).first()
    if exists:
        raise HTTPException(status_code=400, detail="Email ya registrado")
    user = User(email=email, password_hash=hash_password(password), **kwargs)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user
