#!/usr/bin/env python3
import json, sys, re

VENDOR_PATTERNS = {
    "Comida": [r"starbucks|cafe|coffee|restaurant|pizza|burger|mcdonalds|subway|food|grocery|supermarket|walmart|costco"],
    "Transporte": [r"shell|chevron|mobil|fuel|gas station|uber|lyft|taxi|parking"],
    "Vivienda": [r"rent|landlord|mortgage|utilities|water|electric|power|gas bill|internet"],
    "Salud": [r"pharmacy|cvs|walgreens|hospital|clinic|doctor|medical|health|dental|gym"],
    "Servicios": [r"amazon|ebay|apple|microsoft|google|subscription|netflix|spotify"],
    "Ingresos": [r"salary|paycheck|payment|deposit|income|bonus"],
    "Otros": [r"shopping|retail|mall|store|purchase"]
}

def categorize_expense(vendor: str, items: list, categories: list) -> tuple:
    """Categorize an expense"""
    if not vendor:
        return "Otros", 0.5
    
    vendor_lower = vendor.lower()
    items_lower = " ".join(items).lower() if items else ""
    scores = {}
    
    for category in categories:
        score = 0.0
        if category in VENDOR_PATTERNS:
            patterns = VENDOR_PATTERNS[category]
            for pattern in patterns:
                if re.search(pattern, vendor_lower):
                    score += 0.6
                    break
        scores[category] = score
    
    if not scores or max(scores.values()) == 0:
        return "Otros", 0.5
    
    best_category = max(scores, key=scores.get)
    confidence = min(scores[best_category], 0.99)
    return best_category, confidence

def main():
    if len(sys.argv) < 2:
        sys.exit(1)
    
    try:
        data = json.loads(sys.argv[1])
    except json.JSONDecodeError:
        sys.exit(1)
    
    vendor = data.get("vendor", "")
    items = data.get("items", [])
    categories = data.get("available_categories", ["Comida", "Transporte", "Vivienda", "Salud", "Servicios", "Ingresos", "Otros"])
    
    category, confidence = categorize_expense(vendor, items, categories)
    
    output = {"suggested_category": category, "confidence": confidence, "vendor": vendor, "items_analyzed": len(items)}
    print(json.dumps(output, indent=2))

if __name__ == "__main__":
    main()
