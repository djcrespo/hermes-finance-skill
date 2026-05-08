---
name: notification-delivery
description: Schedule automated financial summaries and reports to be delivered via Telegram at your preferred frequency
version: 1.0.0
author: Hermes Finance Team
license: MIT
metadata:
  hermes:
    tags: [finance, notifications, scheduling, telegram, automation]
    category: productivity
    requires_tools: [terminal, execute_code, read_file]
    config:
      - key: finance.telegram_enabled
        description: "Enable Telegram notifications"
        default: "true"
        prompt: "Enable Telegram notifications?"
      - key: finance.notification_schedule
        description: "Cron expression for delivery (e.g., '0 9 * * MON')"
        default: "0 9 * * MON"
        prompt: "Cron schedule"
      - key: finance.notification_format
        description: "Format: text, summary, detailed"
        default: "summary"
        prompt: "Notification format"
---

# Notification & Delivery Manager

Schedule automated financial summaries and reports to be delivered directly to your Telegram, with customizable frequency, format, and content. Get insights delivered right to your phone or desktop without manually checking.

## When to Use

Use this skill to:

- Get weekly summaries - Every Monday morning budget review
- Monthly reports - First day of month financial snapshot
- Budget alerts - When spending exceeds limits
- Cash flow updates - Daily/weekly financial position
- Business insights - Stakeholder reports on a schedule
- Accountability - Regular reminders of financial goals

## Quick Reference

```
/notification-delivery setup              # Configure notifications
/notification-delivery schedule           # View/edit schedule
/notification-delivery test               # Send test notification
/notification-delivery disable            # Pause notifications
```

## Procedure

### Step 1: Initial Setup

When you run this skill, Hermes will:

1. Check Telegram integration status
2. Ask for preferred delivery schedule
3. Select notification format
4. Choose content options
5. Send test notification

### Step 2: Receive Notifications

Notifications arrive automatically on your schedule to Telegram.

### Step 3: Manage Notifications

**View current settings:**
```
/notification-delivery schedule
```

**Pause temporarily:**
```
/notification-delivery disable
```

**Send test now:**
```
/notification-delivery test
```

## Notification Formats

### Format 1: Text Summary (Lightweight)

```
Weekly Finance Summary

Income:    $500
Expenses:  $380
Balance:   $120

Top 3 expenses:
1. Comida $145 (38%)
2. Transporte $95 (25%)
3. Servicios $80 (21%)

Status: On budget ✓
```

### Format 2: Summary with Insights

Same as above, plus insights and recommendations.

### Format 3: Detailed Report

Full transaction list + charts + analysis
(Usually split across multiple messages or file attachment)

## Notification Types

### Daily Briefing

```
☀️ Good Morning! Financial Status for {date}

Daily Balance: $2,156.43
Today's Activity: 2 transactions

This Month So Far:
Income:     $3,500
Expenses:   $1,756
Remaining:  $1,744
```

### Weekly Summary

```
📊 Weekly Summary {week_range}

Total Spend:      $380.50
Daily Average:    $54.36
Trend:            ↓ 5% vs previous week ✓

Budget Status: On track ✓
```

### Monthly Report

```
📊 Monthly Report {month}

Income:     $3,500.00
Expenses:   $2,145.63
Savings:    $1,354.37
Savings %:  38.7%

Key Metrics:
Burn Rate:  61%
Status:     Healthy ✓
```

### Budget Alert

```
🚨 Budget Alert!

Category: Transporte
Budget:   $500
Spent:    $485 (97%)
Remaining: $15

You're approaching limit!
```

## Customization Options

### Content to Include

**Personal Notifications:**
- ✅ Summary (income/expenses)
- ☑️ Budget status
- ☑️ Category breakdown
- ☑️ Trends
- ☑️ Insights & tips
- ☑️ Alerts

**Enterprise Notifications:**
- ✅ P&L summary
- ☑️ Key ratios
- ☑️ Cash position
- ☑️ Revenue trend
- ☑️ Expense summary
- ☑️ Alerts

### Delivery Options

**Frequency:**
- Daily (9am default)
- Weekly (Monday 9am default)
- Bi-weekly
- Monthly (1st of month)
- Custom (any cron expression)

**Format:**
- Text only (lightweight)
- With charts (ASCII diagrams)
- Full report (Excel attachment)

### Common Cron Expressions

- `0 9 * * MON` - Every Monday 9am
- `0 9 * * *` - Every day 9am
- `0 9 1 * *` - 1st of each month 9am
- `0 9 * * 1-5` - Weekdays 9am
- `0 9 * * 0` - Every Sunday 9am

## Examples

### Example 1: Weekly Personal Summary

**Configuration:**
```
Frequency: Every Monday 9am
Format: Summary with insights
Content: Budget + Categories + Tips
```

**Result (Telegram):**
```
📊 Weekly Summary - Week of Jan 15-21

Weekly Activity
Expenses:   $380.50
Average/day: $54.36
Trend:      ↓ 5% vs last week ✓

Top Spending
🛒 Comida       $145.20 (38%)
🚗 Transporte   $ 95.00 (25%)

Budget Status: On track ✓

💡 Insights
• You saved $50 vs last week!
• Food spending still highest
• On track for month ✓
```

### Example 2: Enterprise Daily Cash Position

**Configuration:**
```
Frequency: Every business day 8am
Format: Summary
Content: Revenue + Cash + Key metrics
```

**Result (Telegram):**
```
💼 Daily Cash Report - 2026-01-18

Cash Position
Cash on hand: $45,230
Daily revenue: $2,100
Daily expenses: $1,250
Net daily:     +$850

Monthly P&L (YTD)
Revenue:   $45,000
Expenses:  $22,300
Profit:    $22,700
Margin:    50.4%

Status: ✓ Strong position
```

## Pitfalls

### Notification Not Arriving

**Solutions:**
1. Check Telegram integration: `hermes config show`
2. Verify Hermes is running: `hermes doctor`
3. Test notification: `/notification-delivery test`
4. Check cron schedule: `/notification-delivery schedule`

### Time Zone Issues

**Solution:**
- Cron times are UTC
- Adjust schedule for your timezone

### Too Many Notifications

**Solution:**
- Reduce frequency: `/notification-delivery schedule`
- Or pause: `/notification-delivery disable`

### Message Too Long

**Solution:**
- Switch to "Summary" format instead of "Detailed"
- Or use `/report-generator` for Excel file

## Verification

```bash
# Check Hermes cron jobs
hermes cron list

# View recent notification logs
hermes logs | grep "notification"

# Test sending
/notification-delivery test
```

## Next Steps

After setting up notifications:

1. **Run analytics**: `/analytics` - On-demand analysis
2. **Generate report**: `/report-generator` - Excel export
3. **Adjust schedule**: Change frequency anytime
4. **View history**: Check Telegram for past notifications

---

**Tips:**
- Start with weekly summaries to avoid overload
- Use budget alerts as accountability
- Notifications work while Hermes runs (set up on VPS for always-on)
