from fastapi import APIRouter, Depends, Query
from typing import Optional
from sqlalchemy.orm import Session
from database import get_db
from schemas import ClusteringResponse
from services.clustering import compute_clustering

router = APIRouter()


@router.get("/clustering", response_model=ClusteringResponse)
def get_clustering(
    center_lat: Optional[float] = Query(None),
    center_lng: Optional[float] = Query(None),
    radius_km: float = Query(5.0),
    db: Session = Depends(get_db),
):
    return compute_clustering(db, center_lat, center_lng, radius_km)
