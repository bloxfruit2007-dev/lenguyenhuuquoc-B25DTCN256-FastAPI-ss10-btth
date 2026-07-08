from typing import List
from fastapi import FastAPI, HTTPException, status, Depends
from sqlalchemy.orm import Session

from databasebtth import engine, base, get_db
from modelsbtth import ShipmentModels
from schemasbtth import ShipmentCreate, ShipmetRespone
from userSeviceBTTH import register
base.metadata.create_all(bind=engine)
app = FastAPI()
@app.post('/shipments', response_model=ShipmetRespone, status_code=status.HTTP_201_CREATED)
def add_shipments(ship: ShipmentCreate, db: Session = Depends(get_db)):
    check = register(ship, db)
    if check == 1:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mã vận đơn này đã được khởi tạo trước đó"
        )
    return check
@app.get('/shipments', response_model=List[ShipmetRespone], status_code=status.HTTP_200_OK)
def get_all_shipments(db: Session = Depends(get_db)):
    shipments = db.query(ShipmentModels).all()
    return shipments