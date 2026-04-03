# Failure Analysis — Case 02

## Document Type: Purchase Order (USD, standard layout)

## Raw Document Text
```
PURCHASE ORDER

Buyer: Northwind Traders
Supplier: Allied Components
PO #: PO-2024-3301
Date: September 12, 2024
Delivery Date: October 12, 2024
Currency: USD

Items:
  - Capacitor 100uF: Qty 500, Unit Price $0.75
  - Resistor 10k Ohm: Qty 1000, Unit Price $0.15
  - PCB Board Type-A: Qty 200, Unit Price $3.50

Total: $8,750.00
```

## Expected JSON
```json
{"buyer": "Northwind Traders", "supplier": "Allied Components", "po_number": "PO-2024-3301", "date": "2024-09-12", "delivery_date": "2024-10-12", "currency": "USD", "total": 8750.0, "items": [{"item_name": "Capacitor 100uF", "quantity": 500.0, "unit_price": 0.75}, {"item_name": "Resistor 10k Ohm", "quantity": 1000.0, "unit_price": 0.15}, {"item_name": "PCB Board Type-A", "quantity": 200.0, "unit_price": 3.5}]}
```

## Baseline Model Output
```
Here is the extracted JSON:

```json
{
  "buyer": "Northwind Traders",
  "seller": "Allied Components",
  "purchase_order_number": "PO-2024-3301",
  "date": "2024-09-12",
  "delivery_date": "2024-10-12",
  "currency": "USD",
  "total": 8750.00,
  "items": [
    {"name": "Capacitor 100uF", "qty": 500, "price": 0.75},
    {"name": "Resistor 10k Ohm", "qty": 1000, "price": 0.15},
    {"name": "PCB Board Type-A", "qty": 200, "price": 3.50}
  ]
}
```
```

## What Went Wrong

| Issue Type | Details |
|---|---|
| **Key** | `seller` instead of `supplier` |
| **Key** | `purchase_order_number` instead of `po_number` |
| **Key** | Item objects use `name` instead of `item_name` |
| **Key** | Item objects use `qty` instead of `quantity` |
| **Key** | Item objects use `price` instead of `unit_price` |
| **Format** | Markdown code fences + prose preamble |
| **Type** | All quantities are integers not floats |

## Why It Failed
The model invented semantically equivalent but schema-non-compliant key names. This is a **schema hallucination** — the model understands the concept but uses its own naming conventions rather than the specified schema. This is the most dangerous failure mode because:
1. The values are correct, so the output appears valid to a human review
2. Any downstream JSON parser expecting specific keys will break silently
3. The model has no intrinsic knowledge of which key names the schema requires

## Data-Centric Fix
1. **Add more PO training examples** (currently 30 — consider adding 10-15 more) to reinforce the exact key names
2. **Include "adversarial" examples** where the source document uses various terminology (seller, vendor, supplier) but the output always normalizes to schema keys
3. **Add examples with abbreviated field names** in the input (qty, no., amt.) that must map to full schema keys in the output
