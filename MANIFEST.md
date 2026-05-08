# Project Manifest

## Directory Structure

```
hermes-finance-skills/
├── README.md                           # Main documentation
├── LICENSE                             # MIT License
├── CONTRIBUTING.md                     # Contribution guidelines
├── requirements.txt                    # Python dependencies
├── .gitignore                          # Git exclusions
│
├── initializer/
│   ├── SKILL.md                        # Skill definition & documentation
│   └── scripts/
│       └── init_profile.py             # User profile setup script (184 lines)
│
├── receipt-processor/
│   ├── SKILL.md                        # Skill definition & documentation
│   └── scripts/
│       ├── extract_receipt.py          # Tesseract OCR integration (126 lines)
│       └── categorize_expense.py       # Auto-categorization engine (59 lines)
│
├── analytics-engine/
│   ├── SKILL.md                        # Skill definition & documentation
│   └── scripts/
│       ├── analyze_personal.py         # Personal mode analytics (76 lines)
│       └── analyze_enterprise.py       # Enterprise mode analytics (86 lines)
│
├── report-generator/
│   ├── SKILL.md                        # Skill definition & documentation
│   └── scripts/
│       └── generate_excel.py           # Excel report generation (81 lines)
│
└── notification-delivery/
    ├── SKILL.md                        # Skill definition & documentation
    └── scripts/
        └── schedule_summary.py         # Cron scheduling & Telegram (72 lines)
```

## File Statistics

- **Total Files**: 17
- **Skills**: 5
- **Python Scripts**: 7
- **SKILL.md Files**: 5
- **Documentation Files**: 4 (README, LICENSE, CONTRIBUTING, MANIFEST)
- **Configuration Files**: 2 (.gitignore, requirements.txt)

## Total Lines of Code

- **Python code**: ~684 lines
- **Documentation**: ~1,500+ lines
- **Total**: ~2,200+ lines

## Installation Path

All files should be installed to: `~/.hermes/skills/finance/`

Hermes automatically discovers skills in this directory.

## Dependencies

### System Requirements
- Python 3.11+
- Tesseract OCR (for receipt processing)

### Python Packages
- openpyxl (Excel generation)
- Pillow (Image processing)
- pytesseract (Tesseract OCR binding)

### External Services (Optional)
- Telegram Bot (for notifications - uses existing Hermes integration)

## Key Features

### Skill 1: Finance Hub Initializer
- User profile setup (personal/enterprise mode)
- Currency configuration
- Custom category creation
- Profile reset functionality

### Skill 2: Receipt Intelligence Processor
- OCR-based receipt extraction (Tesseract)
- Vendor-based auto-categorization
- Data validation with suggestions
- JSON export of extracted data

### Skill 3: Financial Analytics Engine
- **Personal Mode**: Spending analysis, budget tracking, trends
- **Enterprise Mode**: P&L statements, financial ratios (ROE, liquidity, leverage)
- Cache-based optimization for large datasets

### Skill 4: Report Generator
- Excel export with formatted tables
- Customizable date ranges and metrics
- Professional formatting for sharing
- Support for both personal and enterprise data

### Skill 5: Notification Delivery
- Cron-based scheduling
- Telegram integration for summaries
- Flexible notification frequency
- Financial alert thresholds

## Data Storage

All user data is stored locally in `~/hermes-finance-data/`:

```
~/hermes-finance-data/
├── user_profile.json              # Configuration & settings
├── transactions/
│   ├── 2026-01.json               # Monthly transaction records
│   └── ...
├── receipts/                       # Processed receipt data
├── reports/                        # Generated Excel files
└── cache/                          # Analytics cache
```

## Configuration

Skills are configured through:
1. Hermes skill metadata (SKILL.md YAML frontmatter)
2. User profile (~/hermes-finance-data/user_profile.json)
3. Environment variables (.hermes/.env)
4. Hermes config (~/.hermes/config.yaml)

## Version Info

- **Suite Version**: 1.0.0
- **Compatible with**: Hermes Agent v0.4+
- **Python**: 3.11+
- **License**: MIT

## Repository Contents Verified

- ✅ All Python scripts compile without errors
- ✅ All SKILL.md files have proper YAML frontmatter
- ✅ All documentation is complete
- ✅ Dependencies properly listed
- ✅ .gitignore configured for sensitive data
- ✅ LICENSE included (MIT)
- ✅ Contributing guidelines provided

## Ready for Repository

This suite is production-ready for:
- GitHub releases
- Package repositories
- Integration with Hermes package manager
- Distribution to other users

---

Last updated: May 2026
