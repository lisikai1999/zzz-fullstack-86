from pydantic import BaseModel
from typing import Optional


class ValuationRequest(BaseModel):
    community_name: Optional[str] = None
    lat: float
    lng: float
    area: float
    floor: int
    total_floors: int
    layout: str
    orientation: str
    decoration: str
    top_n: int = 10


class TransactionOut(BaseModel):
    id: int
    community_name: str
    address: Optional[str]
    lat: float
    lng: float
    area: float
    floor: int
    total_floors: int
    layout: str
    orientation: str
    decoration: str
    total_price: float
    unit_price: float
    transaction_date: str

    class Config:
        from_attributes = True


class AdjustmentDetail(BaseModel):
    floor: float
    orientation: float
    decoration: float
    area: float
    time: float
    total: float


class ComparableCase(BaseModel):
    transaction: TransactionOut
    similarity_score: float
    similarities: list[str]
    differences: list[str]
    adjusted_unit_price: float
    adjustments: AdjustmentDetail


class ValuationResponse(BaseModel):
    target: ValuationRequest
    comparables: list[ComparableCase]
    valuation_low: float
    valuation_high: float
    valuation_mid: float
    confidence: str
    confidence_score: float


class ClusteringPoint(BaseModel):
    lat: float
    lng: float
    avg_price: float
    count: int
    z_score: float


class ClusteringResponse(BaseModel):
    points: list[ClusteringPoint]
    city_avg: float
    city_std: float
    center_lat: float
    center_lng: float


class PriceIndexOut(BaseModel):
    year_month: str
    index_value: float

    class Config:
        from_attributes = True
