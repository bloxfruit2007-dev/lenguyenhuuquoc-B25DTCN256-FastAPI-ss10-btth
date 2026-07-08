from pydantic import BaseModel #dinh dang van ban
class ShipmentCreate(BaseModel):
    tracking_number: str
class ShipmetRespone(BaseModel):
    id: int
    tracking_number: str
    status: str
    class Config:
        from_attributes = True