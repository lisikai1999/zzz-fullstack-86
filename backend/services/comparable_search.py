import math
from datetime import date, timedelta
from sqlalchemy.orm import Session
from models import Transaction


def haversine(lat1: float, lng1: float, lat2: float, lng2: float) -> float:
    R = 6371.0
    dlat = math.radians(lat2 - lat1)
    dlng = math.radians(lng2 - lng1)
    a = math.sin(dlat / 2) ** 2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlng / 2) ** 2
    return R * 2 * math.asin(math.sqrt(a))


def search_comparables(db: Session, target) -> list[dict]:
    today = date.today()
    cutoff = (today - timedelta(days=180)).isoformat()

    # Bounding box for ~1km (roughly 0.01 degrees)
    lat_delta = 0.01
    lng_delta = 0.012

    query = db.query(Transaction).filter(
        Transaction.transaction_date >= cutoff,
        Transaction.layout == target.layout,
        Transaction.lat.between(target.lat - lat_delta, target.lat + lat_delta),
        Transaction.lng.between(target.lng - lng_delta, target.lng + lng_delta),
    )

    candidates = query.all()
    results = []

    for c in candidates:
        same_community = (target.community_name and c.community_name == target.community_name)
        dist = 0.0 if same_community else haversine(target.lat, target.lng, c.lat, c.lng)

        if not same_community and dist > 1.0:
            continue

        area_diff_ratio = abs(c.area - target.area) / target.area
        if area_diff_ratio > 0.20:
            continue

        floor_diff = abs(c.floor - target.floor)
        if floor_diff > 3:
            continue

        s_dist = 1.0 - min(dist / 1.0, 1.0)
        s_area = 1.0 - area_diff_ratio
        s_floor = 1.0 - floor_diff / 3.0
        days_since = (today - date.fromisoformat(c.transaction_date)).days
        s_time = 1.0 - min(days_since / 180.0, 1.0)

        score = 0.35 * s_dist + 0.25 * s_area + 0.20 * s_floor + 0.20 * s_time

        similarities = ["同户型"]
        differences = []

        if same_community:
            similarities.append("同小区")
        else:
            differences.append(f"距离{dist:.0f}m")

        if area_diff_ratio < 0.05:
            similarities.append("面积接近")
        else:
            diff_sqm = c.area - target.area
            differences.append(f"面积{'大' if diff_sqm > 0 else '小'}{abs(diff_sqm):.0f}㎡")

        if floor_diff == 0:
            similarities.append("同楼层")
        else:
            differences.append(f"楼层差{floor_diff}层")

        if c.orientation == target.orientation:
            similarities.append("同朝向")
        else:
            differences.append(f"朝向{c.orientation}")

        if c.decoration == target.decoration:
            similarities.append("同装修")
        else:
            differences.append(f"装修:{c.decoration}")

        results.append({
            "transaction": c,
            "similarity_score": round(score, 4),
            "similarities": similarities,
            "differences": differences,
            "distance_km": dist,
            "days_since": days_since,
        })

    results.sort(key=lambda x: x["similarity_score"], reverse=True)
    return results[:target.top_n]
