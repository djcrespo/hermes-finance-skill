---
name: finance-initializer
description: Set up your financial management profile - choose personal or enterprise mode, configure currency, and define expense categories
version: 1.0.0
author: Hermes Finance Team
license: MIT
metadata:
  hermes:
    tags: [finance, setup, onboarding, personal, enterprise]
    category: productivity
    requires_tools: [terminal, execute_code, read_file]
    config:
      - key: finance.data_dir
        description: "Directory where financial data will be stored"
        default: "~/hermes-finance-data"
        prompt: "Finance data directory path"
      - key: finance.mode
        description: "Finance management mode (personal or enterprise)"
        default: "personal"
        prompt: "Select finance mode"
      - key: finance.currency
        description: "Primary currency for transactions (USD, EUR, MXN, etc)"
        default: "USD"
        prompt: "Primary currency code"
---

# Finance Hub Initializer

Configure your financial management profile on Hermes. This skill sets up your preferences, creates the necessary data structure, and defines how you want to track your finances.

## When to Use

Run this skill **once** when you first start using Hermes for financial management, or **anytime you need to update** your financial profile settings (mode, currency, categories).

**Use cases:**
- First-time setup: configure personal vs enterprise mode
- Add custom expense categories
- Change primary currency
- Switch between financial management modes
- Reset categories to defaults

## Quick Reference

```
/finance-initializer              # Run full setup wizard
/finance-initializer reset        # Reset all settings to defaults
```

## Procedure

### Step 1: Initial Setup (First Time)

When you run this skill for the first time, Hermes will:

1. **Detect existing profile** - Check if `~/hermes-finance-data/user_profile.json` exists
2. **Ask for mode** - "Are you tracking personal finances or enterprise/business finances?"
3. **Set currency** - "What's your primary currency? (USD, EUR, MXN, GBP, AUD, etc.)"
4. **Create directories** - Set up the data structure at `~/hermes-finance-data/`
5. **Define categories** - Show predefined categories and allow you to add custom ones

### Step 2: Category Setup

**Predefined categories:**
- 🛒 Comida (Food)
- 🚗 Transporte (Transport)
- 🏠 Vivienda (Housing)
- ⚕️ Salud (Health)
- 💼 Servicios (Services)
- 💰 Ingresos (Income)
- 📦 Otros (Other)

**What you can do:**
- Keep all predefined categories
- Remove categories you don't need
- Add custom categories (e.g., "Gym", "Subscriptions", "Entertainment")

### Step 3: Confirmation

Once configured, Hermes will:

1. Create `user_profile.json` with your settings
2. Generate empty transaction files for current month
3. Create report directories
4. Display confirmation with your profile summary

**Example output:**
```
✅ Profile Created Successfully

Mode:     Personal
Currency: USD
Categories: [Comida, Transporte, Vivienda, Salud, Servicios, Otros, Gym, Subscriptions]
Data Dir: /home/user/hermes-finance-data

Ready to use! Try uploading a receipt with: /receipt-processor
```

## Configuration Details

### Personal Mode
**Best for:** Individual expense tracking, personal budgeting, household management

**What it includes:**
- Simple income/expense tracking
- Monthly summaries
- Category breakdowns
- Budget alerts
- Personal spending insights

### Enterprise Mode
**Best for:** Business expense management, small business accounting, departmental budgeting

**What it includes:**
- Profit & loss analysis
- Financial ratios (ROE, liquidity, debt ratios)
- Multi-line business tracking
- Advanced trend analysis
- Enterprise reporting

### Currency Support

Any standard ISO 4217 currency code is supported:
- `USD` - US Dollar
- `EUR` - Euro
- `MXN` - Mexican Peso
- `GBP` - British Pound
- `AUD` - Australian Dollar
- `CAD` - Canadian Dollar
- `JPY` - Japanese Yen
- And 150+ others...

## Data Structure Created

After initialization, Hermes creates this structure:

```
~/hermes-finance-data/
├── user_profile.json              # Your settings and categories
├── transactions/
│   └── YYYY-MM.json               # Monthly transaction files
├── receipts/
│   └── (OCR'd receipt data)
├── reports/
│   └── (Generated Excel reports)
└── cache/
    └── (Analytics cache)
```

## Examples

### Example: Personal Finance Setup

**User interaction:**
```
Hermes: What type of financial management?
1. Personal (individual budgeting)
2. Enterprise (business accounting)

> 1

Hermes: What's your primary currency?
> USD

Hermes: Great! Here are predefined categories:
- Comida (Food)
- Transporte (Transport)
- Vivienda (Housing)
- Salud (Health)
- Servicios (Services)
- Otros (Other)

Want to add custom categories? (e.g., "Gym,Entertainment")
> Gym,Entertainment,Subscriptions
```

### Example: Enterprise Setup

```
Hermes: What type of financial management?
1. Personal
2. Enterprise

> 2

Hermes: Currency?
> MXN

Hermes: Enterprise categories:
- Salarios (Payroll)
- Servicios (Services)
- Inventario (Inventory)
- Viajero (Travel)
- Operaciones (Operations)
- Ingresos (Revenue)
- Otros (Other)

Custom categories?
> Consultoría,Marketing,Desarrollo
```

## Pitfalls

### Profile Already Exists
If you run this and a profile already exists, Hermes will ask:
- "Profile found. Want to update it? (Update/Reset/Keep current)"
- **Update**: Modify specific settings
- **Reset**: Start fresh (keeps existing transactions)
- **Keep current**: Do nothing and exit

### Currency Mismatch
If you have transactions in USD but change to EUR, transactions won't be auto-converted. Solution:
- Keep original currency in config
- Or manually migrate in transaction files

### No Categories Defined
If you skip adding categories, the 7 predefined ones will be used. You can always add more later.

## Verification

To verify your setup worked:

```bash
# Check profile file
cat ~/hermes-finance-data/user_profile.json

# Should output something like:
{
  "mode": "personal",
  "currency": "USD",
  "categories": ["Comida", "Transporte", "Vivienda", "Salud", "Servicios", "Ingresos", "Otros", "Gym"],
  "created_at": "2026-01-15T10:30:00Z",
  "updated_at": "2026-01-15T10:30:00Z"
}
```

If you see this JSON with your settings, initialization succeeded!

## Next Steps

Once initialized, you're ready to:

1. **Upload receipts**: `/receipt-processor` - Extract data from images
2. **Analyze finances**: `/analytics` - Get insights on your spending
3. **Generate reports**: `/report-generator` - Create Excel reports
4. **Schedule summaries**: `/notification-delivery` - Get automatic updates

---

**Tips:**
- You can run this skill anytime to update your profile
- Categories are flexible - add/remove as needed
- All your data is stored locally in `~/hermes-finance-data/` - you control backups
- Hermes can access this data across sessions using the memory system
