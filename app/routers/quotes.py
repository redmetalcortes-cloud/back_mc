from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.deps import get_db, token_bearer, get_current_user
from app.schemas.figure import QuoteRequest, QuoteOut
from app.services.quote_service import quote_figure

router = APIRouter(prefix="/figures", tags=["Quotes"])

@router.post("/quote", response_model=QuoteOut)
def make_quote(data: QuoteRequest, authorization: str = Depends(token_bearer), db: Session = Depends(get_db)):
    get_current_user(authorization, db)  # solo validar sesión
    return quote_figure(db, data.figure_id, data.material_id, data.thickness_id, data.quantity)
