# Failure Analysis — Case 04

## Document Type: Purchase Order (USD, compact layout)

## Raw Document Text
```
Apex Corp → FastTrack Supplies | PO FT-7720 | 03/05/2025 (deliver by 04/05/2025) [USD]
Packing Tape (case) x50 @$12.00; Bubble Wrap Roll x20 @$40.00
Total: $3,200.00
```

## Expected JSON
```json
{"buyer": "Apex Corp", "supplier": "FastTrack Supplies", "po_number": "FT-7720", "date": "2025-03-05", "delivery_date": "2025-04-05", "currency": "USD", "total": 3200.0, "items": [{"item_name": "Packing Tape (case)", "quantity": 50.0, "unit_price": 12.0}, {"item_name": "Bubble Wrap Roll", "quantity": 20.0, "unit_price": 40.0}]}
```

## Baseline Model Output
```
Sure, here is the data extracted as JSON:

{
  "buyer": "Apex Corp",
  "supplier": "FastTrack Supplies",
  "po_number": "FT-7720",
  "order_date": "2025-03-05",
  "expected_delivery": "2025-04-05",
  "currency": "USD",
  "total_amount": 3200.00,
  "ordered_items": [
    {"item": "Packing Tape (case)", "quantity": 50, "unit_cost": 12.00},
    {"item": "Bubble Wrap Roll", "quantity": 20, "unit_cost": 40.00}
  ]
}
```

## What Went Wrong

| Issue Type | Details |
|---|---|
| **Key** | `order_date` instead of `date` |
| **Key** | `expected_delivery` instead of `delivery_date` |
| **Key** | `total_amount` instead of `total` |
| **Key** | `ordered_items` instead of `items` |
| **Key** | `item` instead of `item_name` |
| **Key** | `unit_cost` instead of `unit_price` |
| **Format** | Prose preamble |
| **Type** | Quantities are integers |

## Why It Failed
Similar to Case 02 — schema key hallucination with semantically equivalent but non-compliant names. The compact input format made it worse because:
1. The arrow notation (`→`) and bracket notation (`[USD]`) are unusual formats
2. The model compensated by being "more descriptive" with key names (`order_date`, `expected_delivery`, `ordered_items`)
3. Key names like `unit_cost` vs `unit_price` reflect the model's internal vocabulary preferences

## Data-Centric Fix
1. **Add compact-format PO examples** to training data — the model struggles more with unconventional layouts
2. **Increase diversity of arrow-notation and bracket-notation** in training inputs
3. **Add "synonym normalization" training pairs**: examples where source uses "cost", "rate", "price", "charge" but output always maps to `unit_price`
