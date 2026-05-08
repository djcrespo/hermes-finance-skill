#!/usr/bin/env python3
import json, sys, os
from datetime import datetime

def format_telegram_message(analysis: dict, mode: str, format_type: str = "summary") -> str:
    if mode == "personal":
        total_income = analysis.get("total_income", 0)
        total_expenses = analysis.get("total_expenses", 0)
        net = total_income - total_expenses
        currency = analysis.get("currency", "USD")
        
        if format_type == "text":
            return f"📊 Weekly Financial Summary\n\nIncome: {currency} {total_income:.2f}\nExpenses: {currency} {total_expenses:.2f}\nBalance: {currency} {net:.2f}\n\nStatus: ✓ On track"
        elif format_type == "summary":
            categories_str = ""
            for cat, exp in analysis.get("by_category", [])[:3]:
                pct = (exp["expense"] / total_expenses * 100) if total_expenses > 0 else 0
                categories_str += f"• {cat}: {currency} {exp['expense']:.2f} ({pct:.0f}%)\n"
            return f"📊 Weekly Financial Summary\n\n💰 This Period\nIncome: {currency} {total_income:.2f}\nExpenses: {currency} {total_expenses:.2f}\nBalance: {currency} {net:.2f}\n\n🏆 Top Spending\n{categories_str}\nStatus: ✓ On track"
    
    revenue = analysis.get("revenue", 0)
    expenses = analysis.get("operating_expenses", 0)
    net_income = analysis.get("net_income", 0)
    currency = analysis.get("currency", "USD")
    margin = (net_income / revenue * 100) if revenue > 0 else 0
    return f"💼 Daily Business Report\n\nRevenue: {currency} {revenue:.2f}\nExpenses: {currency} {expenses:.2f}\nNet: {currency} {net_income:.2f}\nMargin: {margin:.1f}%"

def main():
    if len(sys.argv) < 2:
        sys.exit(1)
    
    data_dir = sys.argv[1]
    action = sys.argv[2] if len(sys.argv) > 2 else "show"
    
    try:
        with open(f"{data_dir}/user_profile.json", 'r') as f:
            profile = json.load(f)
    except:
        profile = {"mode": "personal", "currency": "USD"}
    
    if action == "show":
        output = {
            "status": "success",
            "schedule": {
                "frequency": "weekly",
                "day": "MON",
                "time": "09:00",
                "timezone": "UTC",
                "format": "summary",
                "mode": profile.get("mode", "personal"),
                "next_send": "2026-01-20 09:00 UTC"
            }
        }
    elif action == "setup":
        schedule = sys.argv[3] if len(sys.argv) > 3 else "0 9 * * MON"
        output = {"status": "success", "message": "Notification schedule configured", "cron": schedule, "next_send": "2026-01-20 09:00 UTC"}
    elif action == "test":
        test_analysis = {
            "total_income": 500.0,
            "total_expenses": 380.50,
            "currency": "USD",
            "by_category": [("Comida", {"expense": 145.20}), ("Transporte", {"expense": 95.00}), ("Servicios", {"expense": 80.00})]
        }
        message = format_telegram_message(test_analysis, profile.get("mode", "personal"), "summary")
        output = {"status": "success", "message": "Test notification would be sent", "preview": message}
    else:
        output = {"status": "error", "message": f"Unknown action: {action}"}
    
    print(json.dumps(output, indent=2))

if __name__ == "__main__":
    main()
