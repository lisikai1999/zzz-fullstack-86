from sqlalchemy import Column, Integer, Float, Text, ForeignKey
from database import Base


class Community(Base):
    __tablename__ = "communities"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(Text, nullable=False, unique=True)
    lat = Column(Float, nullable=False)
    lng = Column(Float, nullable=False)
    district = Column(Text)
    avg_price = Column(Float)


class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    community_id = Column(Integer, ForeignKey("communities.id"), nullable=False)
    community_name = Column(Text, nullable=False)
    address = Column(Text)
    lat = Column(Float, nullable=False)
    lng = Column(Float, nullable=False)
    area = Column(Float, nullable=False)
    floor = Column(Integer, nullable=False)
    total_floors = Column(Integer, nullable=False)
    layout = Column(Text, nullable=False)
    orientation = Column(Text, nullable=False)
    decoration = Column(Text, nullable=False)
    total_price = Column(Float, nullable=False)
    unit_price = Column(Float, nullable=False)
    transaction_date = Column(Text, nullable=False)


class PriceIndex(Base):
    __tablename__ = "price_index"

    id = Column(Integer, primary_key=True, autoincrement=True)
    year_month = Column(Text, nullable=False, unique=True)
    index_value = Column(Float, nullable=False)
