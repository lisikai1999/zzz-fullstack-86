import numpy as np
from sqlalchemy.orm import Session
from services.comparable_search import search_comparables
from services.price_adjustment import adjust_price
from schemas import (
    ValuationRequest, ValuationResponse, ComparableCase,
    TransactionOut, AdjustmentDetail
)


def run_valuation(db: Session, target: ValuationRequest) -> ValuationResponse:
    raw_comparables = search_comparables(db, target)

    comparables = []
    adjusted_prices = []
    similarity_scores = []

    for item in raw_comparables:
        tx = item["transaction"]
        adj = adjust_price(target, tx, db)

        tx_out = TransactionOut.model_validate(tx)
        adj_detail = AdjustmentDetail(
            floor=adj["floor"],
            orientation=adj["orientation"],
            decoration=adj["decoration"],
            area=adj["area"],
            time=adj["time"],
            total=adj["total"],
        )

        case = ComparableCase(
            transaction=tx_out,
            similarity_score=item["similarity_score"],
            similarities=item["similarities"],
            differences=item["differences"],
            adjusted_unit_price=adj["adjusted_unit_price"],
            adjustments=adj_detail,
        )
        comparables.append(case)
        adjusted_prices.append(adj["adjusted_unit_price"])
        similarity_scores.append(item["similarity_score"])

    if not comparables:
        return ValuationResponse(
            target=target,
            comparables=[],
            valuation_low=0,
            valuation_high=0,
            valuation_mid=0,
            confidence="low",
            confidence_score=0.0,
        )

    weights = np.array(similarity_scores)
    prices = np.array(adjusted_prices)
    weighted_avg = float(np.average(prices, weights=weights))

    valuation_mid = round(weighted_avg * target.area / 10000, 2)

    # Dynamic range based on price dispersion (IQR or std)
    if len(prices) >= 4:
        q25, q75 = float(np.percentile(prices, 25)), float(np.percentile(prices, 75))
        half_spread = (q75 - q25) / 2.0 * target.area / 10000
    elif len(prices) > 1:
        half_spread = float(np.std(prices)) * target.area / 10000
    else:
        half_spread = valuation_mid * 0.05

    half_spread = max(half_spread, valuation_mid * 0.02)
    valuation_low = round(valuation_mid - half_spread, 2)
    valuation_high = round(valuation_mid + half_spread, 2)

    confidence_score = _compute_confidence(comparables, prices)
    if confidence_score >= 0.7:
        confidence = "high"
    elif confidence_score >= 0.4:
        confidence = "medium"
    else:
        confidence = "low"

    return ValuationResponse(
        target=target,
        comparables=comparables,
        valuation_low=valuation_low,
        valuation_high=valuation_high,
        valuation_mid=valuation_mid,
        confidence=confidence,
        confidence_score=round(confidence_score, 3),
    )


def _compute_confidence(comparables: list, prices: np.ndarray) -> float:
    n = len(comparables)
    count_score = min(n / 8.0, 1.0)

    avg_sim = np.mean([c.similarity_score for c in comparables])
    sim_score = min(avg_sim / 0.8, 1.0)

    if len(prices) > 1:
        cv = float(np.std(prices) / np.mean(prices))
        consistency_score = max(0, 1.0 - cv * 5)
    else:
        consistency_score = 0.3

    return 0.4 * count_score + 0.3 * sim_score + 0.3 * consistency_score
