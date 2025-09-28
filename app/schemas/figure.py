from pydantic import BaseModel

class FigureOut(BaseModel):
    id: int
    original_name: str
    stored_path: str
    area_cm2: float | None = None
    perimeter_cm: float | None = None

    class Config:
        from_attributes = True

class QuoteRequest(BaseModel):
    figure_id: int
    material_id: int
    thickness_id: int
    quantity: int = 1

class QuoteOut(BaseModel):
    unit_price_cop: float
    total_price_cop: float
