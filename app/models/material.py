from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, func, UniqueConstraint
from sqlalchemy.orm import relationship
from app.database import Base

class Material(Base):
    __tablename__ = "materials"
    id = Column(Integer, primary_key=True)
    name = Column(String(120), unique=True, nullable=False)
    base_price = Column(Float, nullable=False, default=0.0)  # precio base COP
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    thicknesses = relationship("Thickness", back_populates="material", cascade="all, delete-orphan")

class Thickness(Base):
    __tablename__ = "thicknesses"
    id = Column(Integer, primary_key=True)
    material_id = Column(Integer, ForeignKey("materials.id", ondelete="CASCADE"))
    name = Column(String(60), nullable=False)  # ej: "1 mm"
    price = Column(Float, nullable=False, default=0.0)  # COP
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    material = relationship("Material", back_populates="thicknesses")

    __table_args__ = (UniqueConstraint("material_id", "name", name="uq_material_thickness"),)
