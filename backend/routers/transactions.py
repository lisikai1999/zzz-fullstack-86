from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from database import get_db
from models import Transaction
from schemas import TransactionOut

router = APIRouter()


@router.get("/transactions", response_model=list[TransactionOut])
def list_transactions(
    community_name: str = Query(None),
    layout: str = Query(None),
    min_price: float = Query(None),
    max_price: float = Query(None),
    limit: int = Query(50, le=200),
    offset: int = Query(0),
    db: Session = Depends(get_db),
):
    q = db.query(Transaction)
    if community_name:
        q = q.filter(Transaction.community_name == community_name)
    if layout:
        q = q.filter(Transaction.layout == layout)
    if min_price is not None:
        q = q.filter(Transaction.total_price >= min_price)
    if max_price is not None:
        q = q.filter(Transaction.total_price <= max_price)
    q = q.order_by(Transaction.transaction_date.desc())
    return q.offset(offset).limit(limit).all()
