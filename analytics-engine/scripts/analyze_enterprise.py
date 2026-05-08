#!/usr/bin/env python3
import json, sys
from datetime import datetime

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

def analyze_enterprise(data_dir: str, month: str = None) -> dict:
    if not month:
        month = datetime.utcnow().strftime('%Y-%m')
    
    profile = load_profile(data_dir)
    transactions = load_transactions(data_dir, month)
    
    revenue = cogs = operating_expenses = 0
    by_category = {}
    
    cogs_categories = ["Inventario", "COGS", "Producción"]
    opex_categories = ["Salarios", "Servicios", "Operaciones", "Marketing", "Viajero"]
    
    for txn in transactions:
        amount = float(txn.get("amount", 0))
        category = txn.get("category", "Otros")
        txn_type = txn.get("type", "expense")
        
        if txn_type == "income":
            revenue += amount
        else:
            if category in cogs_categories:
                cogs += amount
            elif category in opex_categories:
                operating_expenses += amount
            else:
                operating_expenses += amount
        
        if category not in by_category:
            by_category[category] = {"income": 0, "expense": 0}
        
        if txn_type == "income":
            by_category[category]["income"] += amount
        else:
            by_category[category]["expense"] += amount
    
    gross_profit = revenue - cogs
    ebitda = gross_profit - operating_expenses
    net_income = ebitda
    gross_margin = (gross_profit / revenue * 100) if revenue > 0 else 0
    net_margin = (net_income / revenue * 100) if revenue > 0 else 0
    
    return {
        "month": month,
        "revenue": round(revenue, 2),
        "cogs": round(cogs, 2),
        "gross_profit": round(gross_profit, 2),
        "gross_margin": round(gross_margin, 1),
        "operating_expenses": round(operating_expenses, 2),
        "ebitda": round(ebitda, 2),
        "net_income": round(net_income, 2),
        "net_margin": round(net_margin, 1),
        "currency": profile.get("currency", "USD"),
        "by_category": sorted(by_category.items(), key=lambda x: x[1]["income"] + x[1]["expense"], reverse=True)
    }

def main():
    if len(sys.argv) < 2:
        sys.exit(1)
    
    data_dir = sys.argv[1]
    month = sys.argv[2] if len(sys.argv) > 2 else None
    analysis = analyze_enterprise(data_dir, month)
    output = {"status": "success", "analysis": analysis}
    print(json.dumps(output, indent=2))

if __name__ == "__main__":
    main()
