import json
import pandas as pd

from pathlib import Path
from typing import TypedDict
from pydantic import BaseModel
from src.llm import get_llm


# Azure OpenAI connection

llm = get_llm()

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


# Shared agent memory

class AgentState(TypedDict, total=False):
    question: str
    supervisor: str
    research: str
    plan: str
    report: str
    quality: str
    approved: bool
    attempts: int


# Business data analysis tool

def analyze_business_data():

    sales = pd.read_csv(DATA_DIR / "sales.csv")
    customers = pd.read_csv(DATA_DIR / "customers.csv")
    inventory = pd.read_csv(DATA_DIR / "inventory.csv")

    completed = sales[sales["status"] == "Completed"]

    low_stock = inventory[
        inventory["stock_quantity"] <= inventory["reorder_level"]
    ]

    risk_customers = customers[
        customers["status"] == "At Risk"
    ]

    profit_data = completed.merge(
        inventory[["product_id", "unit_cost"]],
        on="product_id",
        validate="many_to_one"
    )

    profit_data["gross_profit"] = (
        profit_data["unit_price"] - profit_data["unit_cost"]
    ) * profit_data["quantity"]

    results = {
        "currency": "INR",
        "total_orders": len(sales),
        "completed_orders": len(completed),
        "cancelled_orders": int(
            (sales["status"] == "Cancelled").sum()
        ),
        "returned_orders": int(
            (sales["status"] == "Returned").sum()
        ),
        "total_revenue": float(completed["revenue"].sum()),
        "gross_profit": float(
            profit_data["gross_profit"].sum()
        ),
        "revenue_by_product": (
            completed.groupby("product")["revenue"]
            .sum().sort_values(ascending=False).to_dict()
        ),
        "revenue_by_region": (
            completed.groupby("region")["revenue"]
            .sum().sort_values(ascending=False).to_dict()
        ),
        "profit_by_product": (
            profit_data.groupby("product")["gross_profit"]
            .sum().sort_values(ascending=False).to_dict()
        ),
        "total_customers": len(customers),
        "average_satisfaction": float(
            customers["satisfaction_score"].mean()
        ),
        "at_risk_customers": risk_customers.to_dict(
            orient="records"
        ),
        "low_stock_products": low_stock.to_dict(
            orient="records"
        ),
        "customer_segments": (
            customers["customer_type"].value_counts().to_dict()
        ),
        "top_customers": customers.nlargest(
            5, "lifetime_value"
        ).to_dict(orient="records")
    }

    return json.dumps(results, indent=2, default=str)


# Agent 1: Supervisor Agent

def supervisor_agent(state: AgentState):

    response = llm.invoke(f"""
    You are the Supervisor Agent of AgentForce AI.

    User request:
    {state['question']}

    Identify:
    1. Business objective
    2. Required analysis
    3. Relevant business datasets
    4. Expected deliverables

    Create a clear task assignment.
    """)

    return {
        "supervisor": response.content,
        "attempts": 0
    }


# Agent 2: Research Agent

def research_agent(state: AgentState):

    business_data = analyze_business_data()

    return {
        "research": business_data
    }


# Agent 3: Planning Agent

def planning_agent(state: AgentState):

    response = llm.invoke(f"""
    You are a senior Business Planning Agent.

    User question:
    {state['question']}

    Supervisor instructions:
    {state['supervisor']}

    Verified business data:
    {state['research']}

    Previous quality feedback:
    {state.get('quality', 'No previous feedback')}

    Create a detailed business analysis plan.

    Include:
    1. Important findings to investigate
    2. Business problems
    3. Recommended actions
    4. Expected outcomes

    Do not invent data or financial results.
    """)

    return {
        "plan": response.content
    }


# Agent 4: Execution Agent

def execution_agent(state: AgentState):

    response = llm.invoke(f"""
    You are the Execution Agent of AgentForce AI.

    User request:
    {state['question']}

    Verified business data:
    {state['research']}

    Business plan:
    {state['plan']}

    Quality feedback:
    {state.get('quality', 'None')}

    Generate a professional business report.

    Include:
    - Executive summary
    - Key performance indicators
    - Important findings
    - Business risks
    - Actionable recommendations
    - Conclusion

    All financial amounts are in INR.
    Gross profit excludes operating expenses.
    Use only the provided data.
    Clearly identify estimates and recommendations.
    Never invent statistics.
    """)

    return {
        "report": response.content,
        "attempts": state.get("attempts", 0) + 1
    }


# Structured quality evaluation

class QualityResult(BaseModel):
    approved: bool
    feedback: str


# Agent 5: Quality Recheck Agent

def quality_agent(state: AgentState):

    evaluator = llm.with_structured_output(QualityResult)

    result = evaluator.invoke(f"""
    You are a strict Quality Assurance Agent.

    Original question:
    {state['question']}

    Verified business data:
    {state['research']}

    Generated report:
    {state['report']}

    Check whether:
    1. The report answers the user's question.
    2. Financial numbers match the verified data.
    3. No unsupported statistics are included.
    4. Recommendations are practical.
    5. The report is clear and professional.

    Approve only if all checks pass.
    Otherwise reject and provide correction instructions.
    """)

    return {
        "quality": result.feedback,
        "approved": result.approved
    }


# Test business data

if __name__ == "__main__":
    print(analyze_business_data())