#!/usr/bin/env python3
"""Check whether a financial-planning intake JSON is ready for analysis."""

import json
import sys
from pathlib import Path


REQUIRED_PATHS = [
    ("meta", "currency"),
    ("meta", "as_of"),
    ("household", "income_stability"),
    ("monthly", "net_income"),
    ("monthly", "essential_expenses"),
    ("monthly", "debt_payments"),
    ("assets", "cash"),
    ("assets", "investments"),
    ("retirement", "target_age"),
    ("retirement", "desired_monthly_spending_today"),
]


def get_path(data, path):
    current = data
    for key in path:
        if not isinstance(current, dict) or key not in current:
            return None
        current = current[key]
    return current


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: check_intake.py intake.json")

    path = Path(sys.argv[1])
    data = json.loads(path.read_text(encoding="utf-8"))
    missing = [".".join(p) for p in REQUIRED_PATHS if get_path(data, p) is None]
    goals = data.get("goals", [])
    measurable_goals = [
        g for g in goals
        if g.get("name") and g.get("target_date") and g.get("today_cost") is not None
    ]

    monthly = data.get("monthly", {})
    income = monthly.get("net_income", 0) or 0
    expenses = sum(
        monthly.get(k, 0) or 0
        for k in ("essential_expenses", "flexible_expenses", "debt_payments")
    ) + (monthly.get("annual_irregular_expenses", 0) or 0) / 12
    cash = data.get("assets", {}).get("cash", 0) or 0
    essentials = monthly.get("essential_expenses", 0) or 0
    emergency_months = cash / essentials if essentials > 0 else None

    result = {
        "ready_for_full_analysis": not missing and len(measurable_goals) >= 3,
        "missing_required_fields": missing,
        "measurable_goal_count": len(measurable_goals),
        "quick_metrics": {
            "monthly_surplus": round(income - expenses, 2),
            "savings_rate": round((income - expenses) / income, 4) if income > 0 else None,
            "emergency_fund_months": round(emergency_months, 2) if emergency_months is not None else None,
        },
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
