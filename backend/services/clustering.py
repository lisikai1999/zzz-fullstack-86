import numpy as np
from sqlalchemy.orm import Session
from models import Transaction
from schemas import ClusteringPoint, ClusteringResponse


def compute_clustering(db: Session, center_lat: float = None, center_lng: float = None, radius_km: float = 5.0) -> ClusteringResponse:
    if center_lat is None or center_lng is None:
        all_txns = db.query(Transaction.lat, Transaction.lng).all()
        if not all_txns:
            return ClusteringResponse(points=[], city_avg=0, city_std=0, center_lat=0, center_lng=0)
        center_lat = float(np.mean([t.lat for t in all_txns]))
        center_lng = float(np.mean([t.lng for t in all_txns]))

    lat_delta = radius_km / 111.0
    lng_delta = radius_km / (111.0 * np.cos(np.radians(center_lat)))

    txns = db.query(Transaction).filter(
        Transaction.lat.between(center_lat - lat_delta, center_lat + lat_delta),
        Transaction.lng.between(center_lng - lng_delta, center_lng + lng_delta),
    ).all()

    if not txns:
        return ClusteringResponse(points=[], city_avg=0, city_std=0, center_lat=center_lat, center_lng=center_lng)

    lats = np.array([t.lat for t in txns])
    lngs = np.array([t.lng for t in txns])
    prices = np.array([t.unit_price for t in txns])

    cell_size_deg = 0.005  # ~500m

    lat_min, lat_max = lats.min(), lats.max()
    lng_min, lng_max = lngs.min(), lngs.max()

    lat_bins = np.arange(lat_min, lat_max + cell_size_deg, cell_size_deg)
    lng_bins = np.arange(lng_min, lng_max + cell_size_deg, cell_size_deg)

    lat_idx = np.digitize(lats, lat_bins) - 1
    lng_idx = np.digitize(lngs, lng_bins) - 1

    grid = {}
    for i in range(len(txns)):
        key = (lat_idx[i], lng_idx[i])
        if key not in grid:
            grid[key] = []
        grid[key].append(prices[i])

    city_avg = float(prices.mean())
    city_std = float(prices.std()) if len(prices) > 1 else 1.0

    points = []
    for (li, lgi), cell_prices in grid.items():
        if len(cell_prices) < 2:
            continue
        cell_avg = np.mean(cell_prices)
        cell_lat = float(lat_bins[li] + cell_size_deg / 2) if li < len(lat_bins) else float(lat_bins[-1])
        cell_lng = float(lng_bins[lgi] + cell_size_deg / 2) if lgi < len(lng_bins) else float(lng_bins[-1])
        z = (cell_avg - city_avg) / city_std if city_std > 0 else 0

        points.append(ClusteringPoint(
            lat=round(cell_lat, 6),
            lng=round(cell_lng, 6),
            avg_price=round(float(cell_avg), 0),
            count=len(cell_prices),
            z_score=round(float(z), 3),
        ))

    return ClusteringResponse(
        points=points,
        city_avg=round(city_avg, 0),
        city_std=round(city_std, 0),
        center_lat=round(center_lat, 6),
        center_lng=round(center_lng, 6),
    )
