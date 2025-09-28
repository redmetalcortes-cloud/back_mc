from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy.orm import Session
from app.deps import get_db, token_bearer, get_current_user
from app.models.material import Material, Thickness
from app.schemas.material import MaterialIn, MaterialOut, ThicknessIn, ThicknessOut

router = APIRouter(prefix="/materials", tags=["Materials"])

@router.get("", response_model=list[MaterialOut])
def list_materials(db: Session = Depends(get_db)):
    return db.query(Material).all()

@router.post("", response_model=MaterialOut)
def create_material(data: MaterialIn, authorization: str = Depends(token_bearer), db: Session = Depends(get_db)):
    user = get_current_user(authorization, db)
    if not user.is_admin:
        raise HTTPException(status_code=403, detail="Solo admin")

    m = Material(name=data.name, base_price=data.base_price)
    db.add(m)
    db.commit()
    db.refresh(m)
    return m

@router.put("/{material_id}", response_model=MaterialOut)
def update_material(material_id: int, data: MaterialIn, authorization: str = Depends(token_bearer), db: Session = Depends(get_db)):
    user = get_current_user(authorization, db)
    if not user.is_admin:
        raise HTTPException(status_code=403, detail="Solo admin")

    m = db.get(Material, material_id)
    if not m:
        raise HTTPException(status_code=404, detail="Material no encontrado")
    m.name, m.base_price = data.name, data.base_price
    db.commit()
    db.refresh(m)
    return m

@router.post("/{material_id}/thickness", response_model=ThicknessOut)
def add_thickness(material_id: int, data: ThicknessIn, authorization: str = Depends(token_bearer), db: Session = Depends(get_db)):
    user = get_current_user(authorization, db)
    if not user.is_admin:
        raise HTTPException(status_code=403, detail="Solo admin")

    m = db.get(Material, material_id)
    if not m:
        raise HTTPException(status_code=404, detail="Material no encontrado")

    t = Thickness(material_id=material_id, name=data.name, price=data.price)
    db.add(t)
    db.commit()
    db.refresh(t)
    return t
