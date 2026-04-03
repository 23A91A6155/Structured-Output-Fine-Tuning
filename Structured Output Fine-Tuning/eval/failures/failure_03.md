# Failure Analysis — Case 03

## Document Type: Invoice (USD, tabular, multi-item 4+)

## Raw Document Text
```
Invoice from Greenfield Landscaping
No.: GL-5590 | Date: Sep 3, 2024 | Due: Oct 3, 2024
Currency: USD

Description | Qty | Unit Price
Lawn Mowing | 12 | $150.00
Tree Trimming | 4 | $350.00
Mulch Delivery (yards) | 20 | $45.00
Irrigation Repair | 1 | $2,800.00

Subtotal: $9,200.00
Tax: $736.00
Total Due: $9,936.00
```

## Expected JSON
```json
{"vendor": "Greenfield Landscaping", "invoice_number": "GL-5590", "date": "2024-09-03", "due_date": "2024-10-03", "currency": "USD", "subtotal": 9200.0, "tax": 736.0, "total": 9936.0, "line_items": [{"description": "Lawn Mowing", "quantity": 12.0, "unit_price": 150.0}, {"description": "Tree Trimming", "quantity": 4.0, "unit_price": 350.0}, {"description": "Mulch Delivery (yards)", "quantity": 20.0, "unit_price": 45.0}, {"description": "Irrigation Repair", "quantity": 1.0, "unit_price": 2800.0}]}
```

## Baseline Model Output
```
Here's the JSON representation:

{
  "company": "Greenfield Landscaping",
  "inv_no": "GL-5590",
  "invoice_date": "September 3, 2024",
  "payment_due": "October 3, 2024",
  "curr": "USD",
  "sub_total": 9200.00,
  "sales_tax": 736.00,
  "grand_total": 9936.00,
  "services": [
    {"service": "Lawn Mowing", "qty": 12, "rate": 150.00},
    {"service": "Tree Trimming", "qty": 4, "rate": 350.00},
    {"service": "Mulch Delivery (yards)", "qty": 20, "rate": 45.00},
    {"service": "Irrigation Repair", "qty": 1, "rate": 2800.00}
  ]
}
```

## What Went Wrong

| Issue Type | Details |
|---|---|
| **Key** | ALL keys are wrong — `company`, `inv_no`, `invoice_date`, `payment_due`, `curr`, `sub_total`, `sales_tax`, `grand_total`, `services` |
| **Key** | Item keys: `service`, `qty`, `rate` instead of `description`, `quantity`, `unit_price` |
| **Format** | Prose preamble |
| **Format** | Dates as "September 3, 2024" not YYYY-MM-DD |
| **Type** | Quantities are integers |

## Why It Failed
This is the **worst-case failure**: the model completely invented its own schema. Every single key name is different from the specification. The model likely:
1. Drew from general "invoice parsing" patterns in its pretraining data
2. Had no anchor to the specific schema we defined — the prompt alone is insufficient to override pretraining priors
3. Used domain-specific jargon from its training ("services" for a landscaping company, "rate" instead of "unit_price")

## Data-Centric Fix
1. **This is the strongest argument for fine-tuning**: no prompt can reliably override the model's pretraining schema preferences. Only weight updates can embed the exact schema.
2. **Add landscaping/services-style invoices** to training data specifically, since the model maps "services" domain to different key names
3. **Include training examples where source text uses varied terminology** (services/products/items) but output always uses the canonical `line_items` with `description`/`quantity`/`unit_price`
