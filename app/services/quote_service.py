from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.figure import Figure
from app.models.material import Material, Thickness

# 💡 Regla simple de precio (ajústala a tu negocio en COP):
# unit_price = material.base_price + thickness.price
# total = unit_price * quantity
def quote_figure(db: Session, figure_id: int, material_id: int, thickness_id: int, quantity: int):
    fig = db.get(Figure, figure_id)
    mat = db.get(Material, material_id)
    thk = db.get(Thickness, thickness_id)

    if not fig:
        raise HTTPException(status_code=404, detail="Figura no encontrada")
    if not mat:
        raise HTTPException(status_code=404, detail="Material no encontrado")
    if not thk or thk.material_id != mat.id:
        raise HTTPException(status_code=400, detail="Espesor inválido para el material")

    quantity = max(1, int(quantity))
    unit_price = float(mat.base_price) + float(thk.price)
    total = unit_price * quantity
    return {"unit_price_cop": round(unit_price, 2), "total_price_cop": round(total, 2)}
