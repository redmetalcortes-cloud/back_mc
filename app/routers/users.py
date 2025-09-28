from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.deps import get_db, token_bearer, get_current_user
from app.schemas.user import UserOut
from app.models.user import User

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/me", response_model=UserOut)
def me(authorization: str = Depends(token_bearer), db: Session = Depends(get_db)):
    current = get_current_user(authorization, db)
    return current

@router.get("", response_model=list[UserOut])
def list_users(authorization: str = Depends(token_bearer), db: Session = Depends(get_db)):
    current = get_current_user(authorization, db)
    if not current.is_admin:
        raise HTTPException(status_code=403, detail="Solo admin")
    return db.query(User).all()
