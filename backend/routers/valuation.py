from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from schemas import ValuationRequest, ValuationResponse
from services.valuation_engine import run_valuation

router = APIRouter()


@router.post("/valuation", response_model=ValuationResponse)
def create_valuation(request: ValuationRequest, db: Session = Depends(get_db)):
    return run_valuation(db, request)
