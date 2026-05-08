# Hermes Finance Skills Suite

Complete financial management system for Hermes Agent with personal and enterprise modes.

## Overview

This suite provides 5 integrated skills for comprehensive financial management:

1. **Finance Hub Initializer** - Setup & onboarding
2. **Receipt Intelligence Processor** - OCR & expense extraction
3. **Financial Analytics Engine** - Analysis & insights
4. **Report Generator** - Excel report creation
5. **Notification Delivery** - Automated summaries via Telegram

## Installation

### From Repository

Clone the skills into your Hermes skills directory:

```bash
# Clone the repository
git clone <repository-url> ~/.hermes/skills/finance

# Or if the repository structure is different:
git clone <repository-url> hermes-finance-skills
cp -r hermes-finance-skills ~/.hermes/skills/finance
```

All skills are located in `~/.hermes/skills/finance/`

They are automatically discovered by Hermes on startup.

### Prerequisites

- **Hermes Agent** v0.4+
- **Python 3.11+**
- **Tesseract OCR** (for receipt processing)
  ```bash
  # Linux
  sudo apt-get install tesseract-ocr
  
  # macOS
  brew install tesseract
  ```
- **openpyxl** (for Excel export)
  ```bash
  pip install openpyxl
  ```

## Quick Start

### 1. Initialize Your Profile

```bash
hermes chat -q "/finance-initializer"
```

Choose personal or enterprise mode, set currency, define categories.

### 2. Upload Receipts

```bash
hermes chat -q "/receipt-processor"
```

Upload receipt images for automatic extraction and categorization.

### 3. Analyze Your Finances

```bash
hermes chat -q "/analytics"
```

Get personalized insights on spending patterns and financial health.

### 4. Generate Reports

```bash
hermes chat -q "/report-generator"
```

Create professional Excel reports for sharing or archiving.

### 5. Schedule Notifications

```bash
hermes chat -q "/notification-delivery setup"
```

Get automated Telegram summaries on your preferred schedule.

## Skills Details

### Skill 1: Finance Hub Initializer
**Setup and configure your financial profile**
- Location: `initializer/`
- Main file: `initializer/SKILL.md`
- Executable: `initializer/scripts/init_profile.py`

### Skill 2: Receipt Intelligence Processor
**Extract expense data from receipt images**
- Location: `receipt-processor/`
- Main file: `receipt-processor/SKILL.md`
- Executables: `receipt-processor/scripts/extract_receipt.py`, `categorize_expense.py`

### Skill 3: Financial Analytics Engine
**Analyze spending patterns and generate insights**
- Location: `analytics-engine/`
- Main file: `analytics-engine/SKILL.md`
- Executables: `analytics-engine/scripts/analyze_personal.py`, `analyze_enterprise.py`

### Skill 4: Report Generator
**Create professional Excel reports**
- Location: `report-generator/`
- Main file: `report-generator/SKILL.md`
- Executable: `report-generator/scripts/generate_excel.py`

### Skill 5: Notification Delivery
**Schedule automated financial summaries**
- Location: `notification-delivery/`
- Main file: `notification-delivery/SKILL.md`
- Executable: `notification-delivery/scripts/schedule_summary.py`

## Data Storage

All financial data is stored locally in `~/hermes-finance-data/`:

```
~/hermes-finance-data/
├── user_profile.json              # Your settings
├── transactions/
│   ├── 2026-01.json
│   ├── 2026-02.json
│   └── ...
├── receipts/
│   ├── 2026-01-15_starbucks.json
│   └── ...
├── reports/
│   ├── Report_Personal_2026-01.xlsx
│   └── ...
└── cache/
    └── analytics_cache.json
```

**Data is 100% local** - no cloud sync, no external services access your data.

## Features by Mode

### Personal Mode

- 💰 Income/expense tracking
- 📂 Spending by category
- 📊 Budget management
- 📈 Month-over-month trends
- 💡 Spending insights
- 🎯 Savings rate tracking

### Enterprise Mode

- 📋 P&L statements
- 📊 Financial ratios (ROE, liquidity, leverage)
- 💵 Cash flow analysis
- 📈 Revenue trends
- 🏢 Business line profitability
- 📉 Cost analysis

## Usage Examples

### Personal Mode Workflow

```bash
# 1. Initialize
hermes chat -q "/finance-initializer"
# Choose: Personal, USD, default categories

# 2. Add receipts throughout the month
hermes chat -q "/receipt-processor"
# Upload: coffee receipt, grocery receipt, gas receipt

# 3. Check progress
hermes chat -q "/analytics"
# See: "You've spent $450 this month, on budget!"

# 4. End of month report
hermes chat -q "/report-generator month 2026-01"
# Get: Excel file for records

# 5. Schedule future summaries
hermes chat -q "/notification-delivery setup"
# Configure: Weekly Monday 9am
```

### Enterprise Mode Workflow

```bash
# 1. Initialize
hermes chat -q "/finance-initializer"
# Choose: Enterprise, MXN, business categories

# 2. Add business transactions
hermes chat -q "/receipt-processor"

# 3. Review P&L and ratios
hermes chat -q "/analytics"

# 4. Generate quarterly report
hermes chat -q "/report-generator range 2025-10 2026-01"

# 5. Get daily cash position
hermes chat -q "/notification-delivery setup"
# Configure: Daily 8am
```

## Environment Variables

Set in `~/.hermes/.env`:

```bash
# Tesseract path (if not in system PATH)
TESSERACT_PATH=/usr/bin/tesseract
```

## Configuration

Skill-specific settings in `~/.hermes/config.yaml`:

```yaml
skills:
  config:
    finance:
      data_dir: ~/hermes-finance-data
      mode: personal  # or 'enterprise'
      currency: USD
```

## Troubleshooting

### Tesseract not found
```bash
# Check installation
which tesseract

# If missing, install:
sudo apt-get install tesseract-ocr  # Linux
brew install tesseract              # macOS

# Set path in .env if needed
echo "TESSERACT_PATH=$(which tesseract)" >> ~/.hermes/.env
```

### Low OCR confidence
- Use better quality receipt images
- Ensure good lighting
- Keep receipts flat
- Avoid shadows and reflections

### Missing transactions
- Upload more receipts
- Check that transactions were saved:
  ```bash
  cat ~/hermes-finance-data/transactions/2026-01.json
  ```

### Notifications not arriving
- Check Telegram integration: `hermes config show`
- Test manually: `/notification-delivery test`
- Verify Hermes is running

## File Structure

```
~/.hermes/skills/finance/
├── initializer/
│   ├── SKILL.md
│   └── scripts/
│       └── init_profile.py
├── receipt-processor/
│   ├── SKILL.md
│   └── scripts/
│       ├── extract_receipt.py
│       └── categorize_expense.py
├── analytics-engine/
│   ├── SKILL.md
│   └── scripts/
│       ├── analyze_personal.py
│       └── analyze_enterprise.py
├── report-generator/
│   ├── SKILL.md
│   └── scripts/
│       └── generate_excel.py
├── notification-delivery/
│   ├── SKILL.md
│   └── scripts/
│       └── schedule_summary.py
└── README.md (this file)
```

## Security & Privacy

- ✅ All data stored locally in `~/hermes-finance-data/`
- ✅ No external API calls (OCR is local)
- ✅ No cloud sync or external storage required
- ✅ User controls all backups
- ✅ Telegram integration uses Hermes' existing secure channel

## Performance

- Skills run locally - no cloud dependency
- OCR processing: ~2-5 seconds per receipt
- Analysis on 1000+ transactions: <1 second
- Excel generation: 2-10 seconds depending on data size
- All operations are CPU-bound (can run offline)

## License

MIT - See LICENSE file if present

## Support

- **Discord**: [Nous Research Discord](https://discord.gg/NousResearch)
- **GitHub Issues**: Report bugs or request features
- **Documentation**: Full docs in each SKILL.md file

---

**Ready to start?** Run: `hermes chat -q "/finance-initializer"`
