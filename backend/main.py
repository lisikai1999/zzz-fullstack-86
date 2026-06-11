from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
from routers import valuation, transactions, clustering, price_index

Base.metadata.create_all(bind=engine)

app = FastAPI(title="房产自动估值系统", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(valuation.router, prefix="/api")
app.include_router(transactions.router, prefix="/api")
app.include_router(clustering.router, prefix="/api")
app.include_router(price_index.router, prefix="/api")


@app.get("/")
def root():
    return {"message": "房产自动估值系统 API"}
