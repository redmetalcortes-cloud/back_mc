from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, func
from sqlalchemy.orm import relationship
from app.database import Base

class Figure(Base):
    __tablename__ = "figures"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    original_name = Column(String(255), nullable=False)
    stored_path = Column(String(255), nullable=False)
    area_cm2 = Column(Float, nullable=True)      # opcional, si procesas el DXF
    perimeter_cm = Column(Float, nullable=True)  # opcional
    created_at = Column(DateTime(timezone=True), server_default=func.now())
