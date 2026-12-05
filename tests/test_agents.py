import json

from src.agents import analyze_business_data
from src.workflow import quality_decision


def test_total_orders():
    data = json.loads(analyze_business_data())
    assert data["total_orders"] == 30


def test_completed_orders():
    data = json.loads(analyze_business_data())
    assert data["completed_orders"] == 27


def test_total_customers():
    data = json.loads(analyze_business_data())
    assert data["total_customers"] == 20


def test_low_stock_products():
    data = json.loads(analyze_business_data())
    assert len(data["low_stock_products"]) == 7


def test_at_risk_customers():
    data = json.loads(analyze_business_data())
    assert len(data["at_risk_customers"]) == 3


def test_positive_revenue():
    data = json.loads(analyze_business_data())
    assert data["total_revenue"] > 0


def test_quality_approval():
    assert quality_decision({
        "approved": True,
        "attempts": 1
    }) == "approved"


def test_quality_retry():
    assert quality_decision({
        "approved": False,
        "attempts": 1
    }) == "retry"


def test_human_review():
    assert quality_decision({
        "approved": False,
        "attempts": 3
    }) == "human_review"
    