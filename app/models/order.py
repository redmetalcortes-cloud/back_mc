from sqlalchemy import Column, Integer, Float, ForeignKey, DateTime, func, String
from app.database import Base

class Quote(Base):
    __tablename__ = "quotes"
    id = Column(Integer, primary_key=True)
    figure_id = Column(Integer, ForeignKey("figures.id"))
    material_id = Column(Integer, ForeignKey("materials.id"))
    thickness_id = Column(Integer, ForeignKey("thicknesses.id"))
    quantity = Column(Integer, nullable=False, default=1)
    unit_price_cop = Column(Float, nullable=False, default=0.0)
    total_price_cop = Column(Float, nullable=False, default=0.0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Order(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    quote_id = Column(Integer, ForeignKey("quotes.id"))
    status = Column(String(30), default="pending")  # pending, paid, shipped
    tracking_code = Column(String(120), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
