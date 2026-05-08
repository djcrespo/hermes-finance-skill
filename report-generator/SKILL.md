---
name: report-generator
description: Generate professional Excel reports from your financial data - customize metrics, date ranges, and export in production-ready format
version: 1.0.0
author: Hermes Finance Team
license: MIT
metadata:
  hermes:
    tags: [finance, reporting, excel, export, business]
    category: productivity
    requires_tools: [terminal, execute_code, read_file]
    requires_toolsets: [terminal]
---

# Report Generator

Create professional Excel reports from your financial data. Customize which metrics to include, select date ranges, and export in polished format ready for stakeholders, accountants, or your records.

## When to Use

Use this skill to create exportable reports:

- Monthly spending summary for personal budgeting
- P&L statements for business accounting
- Expense breakdown for expense reports
- Tax preparation documents
- Stakeholder reports for investors
- Archive records for historical reference

## Quick Reference

```
/report-generator                   # Generate report (guided)
/report-generator month 2026-01    # Report for specific month
/report-generator range 2025-12 2026-01  # Report for date range
```

## Procedure

### Step 1: Launch Report Builder

Hermes will detect your profile mode and show formatting options.

### Step 2: Select Metrics & Formatting

Choose what to include and styling preferences.

### Step 3: Generate Excel

Hermes will:
- Collect data from `~/hermes-finance-data/`
- Format cells (currency, dates, percentages)
- Apply styling (headers, colors, borders)
- Create multiple sheets
- Save to `~/hermes-finance-data/reports/`

### Step 4: Review & Share

Your Excel file is ready to email, share, or archive.

## Excel File Structure

### Personal Report

```
Report_Personal_2026-01.xlsx

📄 Summary Sheet
├─ Date Range
├─ Totals (Income, Expenses, Net)
└─ Status

📄 Categories Sheet
├─ Category Name | Amount | % of Total

📄 Transactions Sheet
├─ Date | Vendor | Amount | Category
└─ Sortable, filterable

📄 Trends Sheet (Optional)
└─ Month-by-Month Summary
```

### Enterprise Report

```
Report_Enterprise_2026-01.xlsx

📄 P&L Sheet
├─ Revenue, COGS, Gross Profit
├─ Operating Expenses
└─ Net Income & Margin

📄 Ratios Sheet
├─ Profitability
├─ Liquidity
└─ Leverage

📄 By Business Line (if applicable)
└─ Comparison by line

📄 Cash Flow Sheet
└─ Monthly trends
```

## Formatting Details

- **Headers**: Bold, light blue background
- **Totals**: Bold, slightly darker background
- **Alternating rows**: Light gray for readability
- **Column width**: Auto-sized
- **Frozen panes**: Headers always visible
- **Print settings**: Optimized for A4/Letter

## Examples

### Example 1: Personal Monthly Report

```
/report-generator month 2026-01

✅ Report Created

Report_Personal_2026-01.xlsx
- Income $3,500, Expenses $2,145.63
- 7 categories, Food is 30%
- 47 individual transactions
- Compared to December
```

### Example 2: Enterprise Quarterly Report

```
/report-generator range 2025-10 2026-01

✅ Report Created

Report_Enterprise_Q4-2025-Q1-2026.xlsx
- Revenue $180,000, Net Income $15,000
- Margin: 8.3%
- Cash accumulated: $95,000
```

## Customization Options

### Date Ranges

- Current month
- Last 3 months
- Last 6 months
- Last 12 months
- Custom range

### Categories to Include

**Personal:**
- Basic (Income, Expenses, Net)
- + Categories
- + Trends
- + Full Analysis

**Enterprise:**
- P&L only
- + Ratios
- + Cash Flow
- + By-Business-Line

## Verification

```bash
# List recent reports
ls -lh ~/hermes-finance-data/reports/

# Should show files like:
# Report_Personal_2026-01.xlsx
# Report_Enterprise_2025-Q4.xlsx
```

## Next Steps

After generating a report:

1. **Share**: Email to accountant or team
2. **Archive**: Keep for tax records (7 years recommended)
3. **Analyze**: Use for planning discussions
4. **Schedule**: Set monthly automatic reports

---

**Tips:**
- Generate monthly reports for easy tracking
- Archive yearly reports for tax purposes
- Custom date ranges perfect for tax year
