from sqlalchemy import Column, Integer, String, Float
from app.core.database import Base

class Delivery(Base):
    __tablename__ = "deliveries"

    id = Column(Integer, primary_key=True, index=True)
    customer = Column(String)
    status = Column(String)
    value = Column(Float)
