from sqlalchemy.orm import Session
from models import PriceIndex
from datetime import date

ORIENTATION_RANK = {"south-north": 4, "south": 3, "east": 2, "west": 1, "north": 0}
DECORATION_RANK = {"luxury": 3, "renovated": 2, "simple": 1, "blank": 0}
ORIENTATION_STEP = 0.02
DECORATION_STEP = 0.03
AREA_STEP = -0.005


def _floor_premium(floor_num: int, total: int) -> float:
    ratio = floor_num / total
    if ratio > 0.85:
        return -0.03
    if ratio < 0.15:
        return -0.05
    if 0.33 <= ratio <= 0.67:
        return 0.02
    return 0.0


def calc_floor_adjustment(target_floor: int, target_total: int, comp_floor: int, comp_total: int) -> float:
    return _floor_premium(target_floor, target_total) - _floor_premium(comp_floor, comp_total)


def calc_orientation_adjustment(target_orient: str, comp_orient: str) -> float:
    diff = ORIENTATION_RANK.get(target_orient, 2) - ORIENTATION_RANK.get(comp_orient, 2)
    return diff * ORIENTATION_STEP


def calc_decoration_adjustment(target_decor: str, comp_decor: str) -> float:
    diff = DECORATION_RANK.get(target_decor, 1) - DECORATION_RANK.get(comp_decor, 1)
    return diff * DECORATION_STEP


def calc_area_adjustment(target_area: float, comp_area: float) -> float:
    diff_units = (target_area - comp_area) / 10.0
    adj = diff_units * AREA_STEP
    return max(-0.05, min(0.05, adj))


def calc_time_adjustment(transaction_date_str: str, db: Session) -> float:
    today = date.today()
    current_ym = today.strftime("%Y-%m")
    tx_ym = transaction_date_str[:7]

    current_idx = db.query(PriceIndex).filter(PriceIndex.year_month == current_ym).first()
    tx_idx = db.query(PriceIndex).filter(PriceIndex.year_month == tx_ym).first()

    if not current_idx or not tx_idx or tx_idx.index_value == 0:
        return 0.0

    return (current_idx.index_value / tx_idx.index_value) - 1.0


def adjust_price(target, comparable_transaction, db: Session) -> dict:
    floor_adj = calc_floor_adjustment(
        target.floor, target.total_floors,
        comparable_transaction.floor, comparable_transaction.total_floors
    )
    orient_adj = calc_orientation_adjustment(target.orientation, comparable_transaction.orientation)
    decor_adj = calc_decoration_adjustment(target.decoration, comparable_transaction.decoration)
    area_adj = calc_area_adjustment(target.area, comparable_transaction.area)
    time_adj = calc_time_adjustment(comparable_transaction.transaction_date, db)

    total_adj = floor_adj + orient_adj + decor_adj + area_adj + time_adj
    adjusted_price = comparable_transaction.unit_price * (1 + total_adj)

    return {
        "floor": round(floor_adj, 4),
        "orientation": round(orient_adj, 4),
        "decoration": round(decor_adj, 4),
        "area": round(area_adj, 4),
        "time": round(time_adj, 4),
        "total": round(total_adj, 4),
        "adjusted_unit_price": round(adjusted_price, 0),
    }
