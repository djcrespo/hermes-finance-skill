#!/usr/bin/env python3
import json, sys
from datetime import datetime
from pathlib import Path

def load_profile(data_dir: str) -> dict:
    try:
        with open(f"{data_dir}/user_profile.json", 'r') as f:
            return json.load(f)
    except:
        return {"categories": [], "currency": "USD"}

def load_transactions(data_dir: str, year_month: str) -> list:
    try:
        with open(f"{data_dir}/transactions/{year_month}.json", 'r') as f:
            return json.load(f).get("transactions", [])
    except:
        return []

def analyze_personal(data_dir: str, month: str = None) -> dict:
    if not month:
        month = datetime.utcnow().strftime('%Y-%m')
    
    profile = load_profile(data_dir)
    transactions = load_transactions(data_dir, month)
    
    total_income = total_expenses = 0
    by_category = {}
    
    for txn in transactions:
        amount = float(txn.get("amount", 0))
        category = txn.get("category", "Otros")
        txn_type = txn.get("type", "expense")
        
        if txn_type == "income":
            total_income += amount
        else:
            total_expenses += amount
        
        if category not in by_category:
            by_category[category] = {"income": 0, "expense": 0}
        
        if txn_type == "income":
            by_category[category]["income"] += amount
        else:
            by_category[category]["expense"] += amount
    
    net = total_income - total_expenses
    burn_rate = (total_expenses / total_income * 100) if total_income > 0 else 0
    
    sorted_categories = sorted(by_category.items(), key=lambda x: x[1]["expense"], reverse=True)
    
    return {
        "month": month,
        "total_income": round(total_income, 2),
        "total_expenses": round(total_expenses, 2),
        "net": round(net, 2),
        "burn_rate": round(burn_rate, 1),
        "savings_rate": round(100 - burn_rate, 1),
        "currency": profile.get("currency", "USD"),
        "by_category": sorted_categories,
        "transaction_count": len(transactions)
    }

def main():
    if len(sys.argv) < 2:
        sys.exit(1)
    
    data_dir = sys.argv[1]
    month = sys.argv[2] if len(sys.argv) > 2 else None
    analysis = analyze_personal(data_dir, month)
    output = {"status": "success", "analysis": analysis}
    print(json.dumps(output, indent=2))

if __name__ == "__main__":
    main()
