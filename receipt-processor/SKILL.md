---
name: receipt-processor
description: Extract financial data from receipt images using OCR, validate extracted information, and automatically categorize expenses
version: 1.0.0
author: Hermes Finance Team
license: MIT
metadata:
  hermes:
    tags: [finance, receipt, ocr, extraction, validation, categorization]
    category: productivity
    requires_tools: [terminal, execute_code, read_file]
    requires_toolsets: [terminal]
required_environment_variables:
  - name: TESSERACT_PATH
    prompt: "Path to tesseract binary"
    help: "Install with: apt-get install tesseract-ocr (Linux) or brew install tesseract (macOS)"
    required_for: "OCR text extraction from receipt images"
---

# Receipt Intelligence Processor

Extract financial information from receipt images using optical character recognition (OCR), validate the extracted data, and categorize expenses automatically.

## When to Use

Use this skill whenever you have receipt images to process.

**Supported formats:** JPG, PNG, PDF, WebP, BMP

## Quick Reference

```
/receipt-processor                    # Process a receipt image
/receipt-processor validate           # Validate previously extracted data
/receipt-processor list-categories    # Show available expense categories
```

## Procedure

### Step 1: Upload Receipt Image

When you run this skill, Hermes will ask you to upload or provide a receipt image.

### Step 2: OCR Extraction

Hermes will run Tesseract to extract structured data automatically.

### Step 3: Moderate Validation

Validation checks will flag issues but won't block you from proceeding.

### Step 4: Auto-Categorization

Hermes suggests a category based on vendor name and items.

### Step 5: Confirmation & Save

Data is saved to `~/hermes-finance-data/receipts/` and added to monthly transaction file.

## Validation Rules (Moderate)

### Critical Fields
- Amount: > 0, < 999,999.99
- Date: Valid past date (not in future)
- Currency: Recognized code

### Warning Fields
- Amount unusual: > $5,000
- Vendor unknown: Not in database
- Date old: > 90 days ago

## Examples

### Example 1: Coffee Shop Receipt

```
Image: ~/receipts/starbucks.jpg

✓ Extraction:
  Vendor: Starbucks Coffee
  Date: 2026-01-15
  Items: 1x Venti Latte, 1x Blueberry Muffin
  Total: $5.50
  Confidence: 94%

✓ Validation: All fields valid

✓ Categorization: Comida (98%)

✅ Saved!
```

### Example 2: Fuel Station Receipt

```
Image: ~/receipts/shell_fuel.jpg

✓ Extraction:
  Vendor: Shell Gas Station
  Date: 2026-01-15
  Product: Premium Unleaded 93
  Quantity: 12.5 gal
  Total: $36.13
  Confidence: 89%

✓ Validation: OK

✓ Categorization: Transporte (96%)

✅ Saved!
```

## Verification

To verify receipt was processed:

```bash
# Check receipt JSON file
ls ~/hermes-finance-data/receipts/

# Check monthly transaction file
cat ~/hermes-finance-data/transactions/2026-01.json
```

## Next Steps

Once receipts are processed:

1. **Analyze your spending**: `/analytics`
2. **Generate reports**: `/report-generator`
3. **Schedule summaries**: `/notification-delivery`

---

**Tips:**
- Process receipts as soon as you get them
- Better lighting = better OCR confidence
- Keep one receipt per image for best results
