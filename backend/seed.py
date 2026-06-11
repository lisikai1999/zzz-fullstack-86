import random
import math
from datetime import date, timedelta
from database import engine, Base
from models import Community, Transaction, PriceIndex
from sqlalchemy.orm import Session

random.seed(42)

COMMUNITIES = [
    {"name": "阳光花园", "lat": 31.2320, "lng": 121.4750, "district": "浦东", "base_price": 65000},
    {"name": "滨江豪庭", "lat": 31.2380, "lng": 121.4820, "district": "浦东", "base_price": 72000},
    {"name": "翠湖天地", "lat": 31.2250, "lng": 121.4680, "district": "浦东", "base_price": 85000},
    {"name": "世纪公园花苑", "lat": 31.2150, "lng": 121.4550, "district": "浦东", "base_price": 78000},
    {"name": "金桥新村", "lat": 31.2450, "lng": 121.4900, "district": "浦东", "base_price": 52000},
    {"name": "碧云国际", "lat": 31.2280, "lng": 121.5100, "district": "浦东", "base_price": 90000},
    {"name": "联洋花园", "lat": 31.2200, "lng": 121.5050, "district": "浦东", "base_price": 82000},
    {"name": "东方城市花园", "lat": 31.2400, "lng": 121.4600, "district": "浦东", "base_price": 58000},
    {"name": "证大家园", "lat": 31.2100, "lng": 121.4700, "district": "浦东", "base_price": 62000},
    {"name": "仁恒滨江", "lat": 31.2350, "lng": 121.4950, "district": "浦东", "base_price": 95000},
    {"name": "保利瑰丽", "lat": 31.2500, "lng": 121.4700, "district": "浦东", "base_price": 68000},
    {"name": "绿洲康城", "lat": 31.2050, "lng": 121.4850, "district": "浦东", "base_price": 48000},
    {"name": "九城湖滨", "lat": 31.2420, "lng": 121.5200, "district": "浦东", "base_price": 55000},
    {"name": "华城花苑", "lat": 31.2180, "lng": 121.4950, "district": "浦东", "base_price": 60000},
    {"name": "盛世年华", "lat": 31.2300, "lng": 121.5150, "district": "浦东", "base_price": 70000},
]

ORIENTATIONS = ["south", "south-north", "east", "west", "north"]
ORIENT_WEIGHTS = [30, 25, 20, 15, 10]
DECORATIONS = ["luxury", "renovated", "simple", "blank"]
DECOR_WEIGHTS = [15, 35, 30, 20]
LAYOUTS = ["1室1厅1卫", "2室1厅1卫", "2室2厅1卫", "3室1厅1卫", "3室2厅1卫", "3室2厅2卫", "4室2厅2卫", "4室2厅3卫"]
LAYOUT_WEIGHTS = [8, 20, 15, 15, 22, 10, 7, 3]
BUILDING_HEIGHTS = [6, 11, 18, 26, 33]

ORIENT_PREMIUM = {"south-north": 0.04, "south": 0.02, "east": 0.0, "west": -0.02, "north": -0.04}
DECOR_PREMIUM = {"luxury": 0.06, "renovated": 0.03, "simple": 0.0, "blank": -0.03}


def floor_premium(floor_num, total):
    ratio = floor_num / total
    if ratio > 0.85:
        return -0.03
    if ratio < 0.15:
        return -0.05
    if 0.33 <= ratio <= 0.67:
        return 0.02
    return 0.0


def generate_price_index():
    indices = []
    today = date.today()
    value = 100.0
    for i in range(12, 0, -1):
        month_date = today - timedelta(days=30 * i)
        ym = month_date.strftime("%Y-%m")
        indices.append({"year_month": ym, "index_value": round(value, 2)})
        value *= 1 + random.uniform(-0.005, 0.015)
    indices.append({"year_month": today.strftime("%Y-%m"), "index_value": round(value, 2)})
    return indices


def generate_transactions(community, community_id):
    transactions = []
    count = random.randint(15, 25)
    today = date.today()

    for _ in range(count):
        total_floors = random.choice(BUILDING_HEIGHTS)
        floor_num = random.randint(1, total_floors)
        area = round(max(40, min(200, random.gauss(95, 25))), 1)
        layout = random.choices(LAYOUTS, weights=LAYOUT_WEIGHTS)[0]
        orientation = random.choices(ORIENTATIONS, weights=ORIENT_WEIGHTS)[0]
        decoration = random.choices(DECORATIONS, weights=DECOR_WEIGHTS)[0]

        days_ago = random.randint(1, 240)
        tx_date = today - timedelta(days=days_ago)

        noise = random.gauss(0, 0.08)
        unit_price = community["base_price"] * (
            1
            + noise
            + floor_premium(floor_num, total_floors)
            + ORIENT_PREMIUM[orientation]
            + DECOR_PREMIUM[decoration]
        )
        unit_price = round(max(unit_price, community["base_price"] * 0.7), 0)
        total_price = round(unit_price * area / 10000, 2)

        lat_offset = random.gauss(0, 0.001)
        lng_offset = random.gauss(0, 0.001)

        transactions.append({
            "community_id": community_id,
            "community_name": community["name"],
            "address": f"{community['name']}{random.randint(1, 20)}号楼{floor_num}0{random.randint(1,4)}室",
            "lat": round(community["lat"] + lat_offset, 6),
            "lng": round(community["lng"] + lng_offset, 6),
            "area": area,
            "floor": floor_num,
            "total_floors": total_floors,
            "layout": layout,
            "orientation": orientation,
            "decoration": decoration,
            "total_price": total_price,
            "unit_price": unit_price,
            "transaction_date": tx_date.isoformat(),
        })
    return transactions


def seed():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    with Session(engine) as session:
        for i, c in enumerate(COMMUNITIES, 1):
            comm = Community(
                id=i,
                name=c["name"],
                lat=c["lat"],
                lng=c["lng"],
                district=c["district"],
                avg_price=c["base_price"],
            )
            session.add(comm)

            txns = generate_transactions(c, i)
            for t in txns:
                session.add(Transaction(**t))

        indices = generate_price_index()
        for idx in indices:
            session.add(PriceIndex(**idx))

        session.commit()
        tx_count = session.query(Transaction).count()
        print(f"Seeded {len(COMMUNITIES)} communities, {tx_count} transactions, {len(indices)} price index entries.")


if __name__ == "__main__":
    seed()
