# Failure Analysis — Case 01

## Document Type: Invoice (USD, standard layout)

## Raw Document Text
```
INVOICE

From: Redwood Analytics
Invoice #: INV-2025-5501
Date: 03/10/2025
Due Date: 04/10/2025
Currency: USD

Items:
  - Data Pipeline Setup: Qty 1, Unit Price $2,400.00

Subtotal: $2,400.00
Tax: $216.00
Total: $2,616.00
```

## Expected JSON
```json
{"vendor": "Redwood Analytics", "invoice_number": "INV-2025-5501", "date": "2025-03-10", "due_date": "2025-04-10", "currency": "USD", "subtotal": 2400.0, "tax": 216.0, "total": 2616.0, "line_items": [{"description": "Data Pipeline Setup", "quantity": 1.0, "unit_price": 2400.0}]}
```

## Baseline Model Output
```
Sure! Here is the extracted JSON:

```json
{
  "vendor": "Redwood Analytics",
  "invoice_number": "INV-2025-5501",
  "date": "March 10, 2025",
  "due_date": "April 10, 2025",
  "currency": "USD",
  "subtotal": "$2,400.00",
  "tax": "$216.00",
  "total": "$2,616.00",
  "line_items": [
    {"description": "Data Pipeline Setup", "quantity": 1, "unit_price": "$2,400.00"}
  ]
}
```
```

## What Went Wrong

| Issue Type | Details |
|---|---|
| **Format** | Output wrapped in markdown code fences (`` ```json ... ``` ``) |
| **Format** | Prose preamble: "Sure! Here is the extracted JSON:" |
| **Type** | Subtotal, tax, total, unit_price are strings with "$" and commas, not floats |
| **Type** | Quantity is integer (1) instead of float (1.0) |
| **Format** | Dates are "March 10, 2025" style instead of YYYY-MM-DD |

## Why It Failed
The base instruct model is trained on conversational data where being "helpful" means adding context and formatting. It:
1. Echoed the dollar-sign formatting from the source document instead of converting to numeric floats
2. Added conversational framing (prose + markdown) as that's its default helpful behavior
3. Converted the numeric date 03/10/2025 to a "readable" format rather than ISO standard

## Data-Centric Fix
1. **Include more training examples** with dollar-sign and comma-formatted numbers in the input, paired with clean float outputs — teaches the model to strip formatting
2. **Add examples** where source dates use MM/DD/YYYY but output uses YYYY-MM-DD — explicitly teaches date conversion
3. **Ensure zero training examples** contain markdown fences or prose in the output field — the model should never see this pattern as acceptable output
