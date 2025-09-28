from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session
from app.deps import get_db, token_bearer, get_current_user
from app.services.figure_service import process_figure_upload
from app.schemas.figure import FigureOut

router = APIRouter(prefix="/figures", tags=["Figures"])

@router.post("/upload", response_model=FigureOut)
def upload_figure(file: UploadFile = File(...), authorization: str = Depends(token_bearer), db: Session = Depends(get_db)):
    user = get_current_user(authorization, db)
    fig = process_figure_upload(db, user.id, file)
    return fig

@router.get("/my", response_model=list[FigureOut])
def my_figures(authorization: str = Depends(token_bearer), db: Session = Depends(get_db)):
    user = get_current_user(authorization, db)
    from app.models.figure import Figure
    return db.query(Figure).filter_by(user_id=user.id).order_by(Figure.id.desc()).all()
