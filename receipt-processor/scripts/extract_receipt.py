#!/usr/bin/env python3
"""Receipt Extraction Script - Extract financial data from receipt images using OCR"""

import json, os, sys, subprocess, re
from datetime import datetime
from pathlib import Path

def extract_text_from_image(image_path: str, tesseract_path: str = "tesseract") -> tuple:
    """Extract text from image using Tesseract OCR"""
    try:
        if not os.path.exists(image_path):
            return "", 0
        result = subprocess.run(
            [tesseract_path, image_path, "stdout", "-l", "eng"],
            capture_output=True, text=True, timeout=30
        )
        if result.returncode != 0:
            return "", 0
        text = result.stdout
        confidence = min(0.95, 0.6 + (len(text.split()) / 1000))
        return text, confidence
    except Exception:
        return "", 0

def parse_receipt_data(text: str) -> dict:
    """Parse extracted text into structured receipt data"""
    receipt_data = {"date": None, "vendor": None, "amount": None, "tax": None, "items": [], "currency": "USD", "raw_text": text}
    
    lines = text.split('\n')
    amount_pattern = r'(?:[\$€£₹]?\s*)(\d+[.,]\d{2})'
    amounts = re.findall(amount_pattern, text)
    if amounts:
        receipt_data["amount"] = float(amounts[-1].replace(',', ''))
    
    date_patterns = [r'(\d{1,2}[-/]\d{1,2}[-/]\d{2,4})', r'(\d{4}[-/]\d{1,2}[-/]\d{1,2})']
    for pattern in date_patterns:
        match = re.search(pattern, text)
        if match:
            date_str = match.group(1)
            for fmt in ['%m-%d-%Y', '%m/%d/%y', '%Y-%m-%d', '%m/%d/%Y']:
                try:
                    parsed = datetime.strptime(date_str, fmt)
                    receipt_data["date"] = parsed.strftime('%Y-%m-%d')
                    break
                except ValueError:
                    continue
    
    for line in lines[:10]:
        line = line.strip()
        if line and len(line) > 3 and len(line) < 50:
            if not re.match(r'^[\d\s\-/:$€£]+$', line):
                receipt_data["vendor"] = line
                break
    
    for line in lines:
        line = line.strip()
        if line and not re.match(r'^[\d\s\-/:$€£,.]+$', line) and 3 < len(line) < 80:
            receipt_data["items"].append(line)
    
    receipt_data["items"] = receipt_data["items"][:20]
    return receipt_data

def validate_receipt(data: dict) -> dict:
    """Validate receipt data - moderate validation"""
    issues = []
    warnings = []
    
    if data.get("amount") is None:
        issues.append("Amount not found")
    elif data["amount"] <= 0 or data["amount"] > 999999.99:
        issues.append(f"Amount invalid: {data['amount']}")
    elif data["amount"] > 5000:
        warnings.append(f"Amount high: {data['amount']}")
    
    if data.get("date") is None:
        warnings.append("Date not found (will use today)")
        data["date"] = datetime.utcnow().strftime('%Y-%m-%d')
    else:
        try:
            parsed = datetime.strptime(data["date"], '%Y-%m-%d')
            if parsed > datetime.utcnow():
                issues.append(f"Date in future: {data['date']}")
            elif (datetime.utcnow() - parsed).days > 90:
                warnings.append(f"Date is old: {data['date']}")
        except ValueError:
            issues.append(f"Invalid date format: {data['date']}")
    
    if not data.get("vendor"):
        warnings.append("Vendor name not extracted (marked as 'Unknown')")
        data["vendor"] = "Unknown Merchant"
    
    valid_currencies = ["USD", "EUR", "MXN", "GBP", "AUD", "CAD", "JPY", "CHF", "INR"]
    if data.get("currency") not in valid_currencies:
        warnings.append(f"Currency {data.get('currency')} not in standard list")
    
    return {"valid": len(issues) == 0, "issues": issues, "warnings": warnings, "data": data}

def main():
    if len(sys.argv) < 2:
        sys.exit(1)
    
    image_path = sys.argv[1]
    tesseract_path = sys.argv[2] if len(sys.argv) > 2 else os.environ.get("TESSERACT_PATH", "tesseract")
    
    text, confidence = extract_text_from_image(image_path, tesseract_path)
    if not text:
        print(json.dumps({"success": False, "error": "Could not extract text from image"}))
        sys.exit(1)
    
    receipt_data = parse_receipt_data(text)
    receipt_data["ocr_confidence"] = confidence
    validation = validate_receipt(receipt_data)
    
    output = {
        "success": validation["valid"],
        "data": validation["data"],
        "issues": validation["issues"],
        "warnings": validation["warnings"],
        "confidence": confidence,
        "items_found": len(receipt_data.get("items", []))
    }
    
    print(json.dumps(output, indent=2))

if __name__ == "__main__":
    main()
