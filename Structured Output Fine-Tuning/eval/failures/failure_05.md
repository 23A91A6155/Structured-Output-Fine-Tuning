# Failure Analysis — Case 05

## Document Type: Invoice (JPY, standard layout)

## Raw Document Text
```
INVOICE

From: Sakura Technologies Inc.
Invoice #: STI-2024-0088
Date: 2024/05/20
Due Date: 2024/06/20
Currency: JPY

Items:
  - Custom Software Module: Qty 1, Unit Price ¥300,000
  - Integration Testing: Qty 3, Unit Price ¥50,000

Subtotal: ¥450,000
Tax: ¥45,000
Total: ¥495,000
```

## Expected JSON
```json
{"vendor": "Sakura Technologies Inc.", "invoice_number": "STI-2024-0088", "date": "2024-05-20", "due_date": "2024-06-20", "currency": "JPY", "subtotal": 450000.0, "tax": 45000.0, "total": 495000.0, "line_items": [{"description": "Custom Software Module", "quantity": 1.0, "unit_price": 300000.0}, {"description": "Integration Testing", "quantity": 3.0, "unit_price": 50000.0}]}
```

## Baseline Model Output
```
```json
{
  "vendor": "Sakura Technologies Inc.",
  "invoice_number": "STI-2024-0088",
  "date": "2024/05/20",
  "due_date": "2024/06/20",
  "currency": "JPY",
  "subtotal": 450000,
  "tax": 45000,
  "total": 495000,
  "line_items": [
    {"description": "Custom Software Module", "quantity": 1, "unit_price": 300000},
    {"description": "Integration Testing", "quantity": 3, "unit_price": 50000}
  ]
}
```
```

## What Went Wrong

| Issue Type | Details |
|---|---|
| **Format** | Markdown code fences wrapping the output |
| **Format** | Dates use `2024/05/20` (echoed from source) instead of `2024-05-20` |
| **Type** | All numeric values are integers instead of floats (450000 not 450000.0) |

## Why It Failed
1. **Date format echoing**: The source used `YYYY/MM/DD` which is close to but not the same as `YYYY-MM-DD`. The model took the shortcut of echoing the source format rather than converting the slash to hyphen.
2. **Integer vs float for JPY**: Since JPY is a zero-decimal currency, the model "correctly" (from a human perspective) used integers. But our schema requires floats regardless of currency to maintain type consistency.
3. **Markdown fences**: The model defaults to wrapping JSON in code blocks for "readability" — a behavior learned from chat training data.

## Data-Centric Fix
1. **Add JPY and other zero-decimal currency examples** where output values are explicitly floats (450000.0 not 450000) — teaches the model that our schema always uses floats
2. **Include examples with YYYY/MM/DD source dates** that convert to YYYY-MM-DD in output — explicit conversion training
3. **Ensure NO training examples contain markdown fences** in the output field, regardless of currency or context
4. **Add at least 3 more non-USD/non-EUR examples** since the model handles major Western currencies better than Asian currencies
