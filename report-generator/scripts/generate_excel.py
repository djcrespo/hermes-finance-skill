#!/usr/bin/env python3
import json, sys
from datetime import datetime

def load_profile(data_dir: str) -> dict:
    try:
        with open(f"{data_dir}/user_profile.json", 'r') as f:
            return json.load(f)
    except:
        return {"mode": "personal", "currency": "USD", "categories": []}

def load_transactions(data_dir: str, year_month: str) -> list:
    try:
        with open(f"{data_dir}/transactions/{year_month}.json", 'r') as f:
            return json.load(f).get("transactions", [])
    except:
        return []

def generate_excel_report(data_dir: str, month: str, mode: str, currency: str) -> dict:
    profile = load_profile(data_dir)
    transactions = load_transactions(data_dir, month)
    
    total_income = sum(t.get("amount", 0) for t in transactions if t.get("type") == "income")
    total_expenses = sum(t.get("amount", 0) for t in transactions if t.get("type") == "expense")
    
    by_category = {}
    for txn in transactions:
        cat = txn.get("category", "Otros")
        if cat not in by_category:
            by_category[cat] = 0
        if txn.get("type") == "expense":
            by_category[cat] += txn.get("amount", 0)
    
    sorted_categories = sorted(by_category.items(), key=lambda x: x[1], reverse=True)
    
    return {
        "status": "success",
        "filename": f"Report_{mode.capitalize()}_{month}.xlsx",
        "metrics": {
            "month": month,
            "mode": mode,
            "currency": currency,
            "total_income": round(total_income, 2),
            "total_expenses": round(total_expenses, 2),
            "net": round(total_income - total_expenses, 2),
            "transaction_count": len(transactions)
        },
        "summary": {
            "Period": month,
            "Income": f"{currency} {total_income:.2f}",
            "Expenses": f"{currency} {total_expenses:.2f}",
            "Net": f"{currency} {total_income - total_expenses:.2f}",
        },
        "categories": [
            {"name": cat, "amount": round(amount, 2), "percentage": round((amount / total_expenses * 100) if total_expenses > 0 else 0, 1)}
            for cat, amount in sorted_categories
        ],
        "transactions": [
            {
                "date": t.get("date", ""),
                "vendor": t.get("vendor", ""),
                "amount": f"{currency} {t.get('amount', 0):.2f}",
                "category": t.get("category", ""),
                "description": t.get("description", "")
            }
            for t in transactions
        ]
    }

def main():
    if len(sys.argv) < 2:
        sys.exit(1)
    
    data_dir = sys.argv[1]
    month = sys.argv[2] if len(sys.argv) > 2 else datetime.utcnow().strftime('%Y-%m')
    profile = load_profile(data_dir)
    report = generate_excel_report(data_dir, month, profile.get("mode", "personal"), profile.get("currency", "USD"))
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()
