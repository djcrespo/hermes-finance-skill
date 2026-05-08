---
name: analytics-engine
description: Analyze your financial data with personalized insights - spending patterns, category breakdown, budget alerts, and enterprise financial ratios
version: 1.0.0
author: Hermes Finance Team
license: MIT
metadata:
  hermes:
    tags: [finance, analytics, insights, reporting, analysis]
    category: productivity
    requires_tools: [terminal, execute_code, read_file]
    requires_toolsets: [terminal]
---

# Financial Analytics Engine

Deep-dive into your financial data with personalized analytics. Get spending insights, category breakdowns, budget alerts, and enterprise financial ratios based on your profile mode.

## When to Use

Use this skill to understand your finances:

- "How much did I spend last month?"
- "What are my top spending categories?"
- "Am I on budget?"
- "How do my expenses compare to last month?"
- "What's my cash flow situation?" (Enterprise)
- "What's my profit margin?" (Enterprise)

## Quick Reference

```
/analytics                          # Full analysis for current month
/analytics month 2025-12           # Analyze specific month
/analytics compare                  # Compare last 2 months
/analytics budget                   # Check budget status
```

## Personal Mode Metrics

- Total Income & Expenses
- Net Income (Balance)
- Burn Rate (% of income spent)
- Savings Rate
- Spending by Category
- Month-over-Month Comparison
- Budget Status

## Enterprise Mode Metrics

- Revenue, COGS, Gross Profit & Margin
- Operating Expenses
- EBITDA & Net Income
- Financial Ratios (ROE, Current Ratio, Debt/Equity)
- Business Line Performance
- Cash Flow Trends

## Examples

### Example 1: Personal Monthly Review

```
✓ Full personal analysis loads
✓ Shows: income, expenses, category breakdown
✓ Compares to December
✓ Alerts: Transport budget getting tight
✓ Recommendations: Review subscriptions
```

### Example 2: Enterprise Quarterly Review

```
✓ P&L Summary loads
✓ Shows: Revenue up 3%, Expenses up 2%
✓ Net margin: 15.6% (healthy)
✓ Cash reserves: $117.7K (good)
✓ Recommendations: Consider reinvestment
```

## Next Steps

After analyzing:

1. **Generate report**: `/report-generator` - Create Excel summary
2. **Set budget**: Configure spending limits
3. **Schedule alerts**: `/notification-delivery` - Monthly reminders
4. **Deep dive**: Ask specific questions about categories

---

**Tips:**
- Run analytics monthly to track trends
- More transactions = better insights
- All calculations happen locally
