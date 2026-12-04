# Financial model (USD)

All inputs are illustrative assumptions from `scenario_assumptions.csv`, not quotes or forecasts. The spreadsheet contains independently editable inputs; CSV is the baseline snapshot. Re-run the Python analysis after changing the CSV; Excel changes do not automatically update CSV.

- Direct costs = sum of seven cost categories.
- Contingency = direct costs × contingency rate.
- Total cost = direct costs + contingency.
- Revenue = sponsor fee + other commercial revenue.
- Contribution = revenue − total cost (before tax and overhead).
- Margin = contribution / revenue; undefined at zero revenue.
- Minimum non-negative break-even sponsor fee = MAX(0, total cost − other revenue).
- Minimum non-negative sponsor fee for target margin = MAX(0, total cost / (1 − target margin) − other revenue), valid for 0 ≤ target margin < 1 and positive resulting revenue.
- Sensitivity = hypothetical sponsor fee + base other revenue − base total cost × cost multiplier.

The previous formula incorrectly divided (cost − other revenue) by (1 − margin). The correction gives $37,125 / $48,625 / $62,000 for the three baseline scenarios. Collectible revenue, taxes, corporate overhead and unagreed revenue shares are excluded. Additional organizer inventory or rights fees may increase actual costs.
