from sqlalchemy.orm import Session  # tuong tu voi chuc nang
from modelsbtth import ShipmentModels
from schemasbtth import ShipmentCreate
def register(ship: ShipmentCreate, db: Session): # chuc nang tao moi
    check = db.query(ShipmentModels).filter(ShipmentModels.tracking_number == ship.tracking_number).first()
    if check is not None:
        return 1
    new_shipment = ShipmentModels(tracking_number=ship.tracking_number)
    db.add(new_shipment)
    db.commit()
    db.refresh(new_shipment)
    return new_shipment