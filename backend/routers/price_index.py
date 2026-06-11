from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models import PriceIndex
from schemas import PriceIndexOut

router = APIRouter()


@router.get("/price-index", response_model=list[PriceIndexOut])
def get_price_index(db: Session = Depends(get_db)):
    return db.query(PriceIndex).order_by(PriceIndex.year_month).all()
