from pydantic import BaseModel
from typing import List

class ThicknessIn(BaseModel):
    name: str
    price: float

class ThicknessOut(ThicknessIn):
    id: int
    class Config:
        from_attributes = True

class MaterialIn(BaseModel):
    name: str
    base_price: float

class MaterialOut(MaterialIn):
    id: int
    thicknesses: List[ThicknessOut] = []
    class Config:
        from_attributes = True
