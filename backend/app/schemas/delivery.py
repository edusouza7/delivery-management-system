from pydantic import BaseModel

class DeliveryCreate(BaseModel):
    customer: str
    status: str
    value: float
