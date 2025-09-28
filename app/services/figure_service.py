import os
from pathlib import Path
from fastapi import HTTPException, UploadFile
from sqlalchemy.orm import Session
from app.models.figure import Figure

STORAGE_DIR = Path("storage")

def save_figure_file(file: UploadFile) -> str:
    STORAGE_DIR.mkdir(parents=True, exist_ok=True)
    safe_name = file.filename.replace("..", "_")
    dest = STORAGE_DIR / safe_name
    with dest.open("wb") as f:
        f.write(file.file.read())
    return str(dest)

def process_figure_upload(db: Session, user_id: int, file: UploadFile) -> Figure:
    if not file.filename.lower().endswith(".dxf"):
        raise HTTPException(status_code=400, detail="Formato no soportado. Solo .dxf")

    path = save_figure_file(file)
    fig = Figure(user_id=user_id, original_name=file.filename, stored_path=path)
    db.add(fig)
    db.commit()
    db.refresh(fig)
    return fig
