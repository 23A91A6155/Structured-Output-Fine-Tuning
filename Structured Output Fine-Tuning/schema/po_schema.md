# Purchase Order Schema Definition

## Overview
This schema defines the required JSON structure for extracting purchase order data from unstructured business documents. All outputs MUST conform strictly to this schema.

---

## Required Keys

| Key | Type | Format / Constraint | When Missing |
|-----|------|---------------------|--------------|
| `buyer` | `string` | Purchasing company/person name. | `null` |
| `supplier` | `string` | Supplying company/person name. | `null` |
| `po_number` | `string` | Alphanumeric. Preserve original formatting (hyphens, prefixes). | `null` |
| `date` | `string` | `YYYY-MM-DD` (ISO 8601 date). Must be converted from any source format. | `null` |
| `delivery_date` | `string \| null` | `YYYY-MM-DD` or `null` if not present. | `null` |
| `currency` | `string` | 3-letter ISO 4217 code (e.g., `USD`, `EUR`, `INR`, `GBP`, `JPY`). | `"USD"` (default) |
| `total` | `float` | Decimal number. No currency symbols. Must be numeric, not string. | `0.0` |
| `items` | `array` | Array of item objects (see below). Minimum 1 item expected. | `[]` |

---

## Item Object Schema

Each object inside `items` MUST have:

| Key | Type | Format / Constraint | When Missing |
|-----|------|---------------------|--------------|
| `item_name` | `string` | Product/service name. Preserve original wording. | `"Unknown Item"` |
| `quantity` | `float` | Numeric quantity. Integer values expressed as float (e.g., `5.0`). | `1.0` |
| `unit_price` | `float` | Price per unit. No currency symbols. Must be numeric. | `0.0` |

---

## Format Rules

1. **Dates**: Always `YYYY-MM-DD`. Convert from `MM/DD/YYYY`, `DD-Mon-YYYY`, `Month DD, YYYY`, etc.
2. **Numbers**: Always JSON numeric types (`float`). Never strings like `"$3,500.00"` — use `3500.00`.
3. **Currency**: Always 3-letter uppercase ISO 4217 code.
4. **Null handling**: Use JSON `null` (not `"null"`, `"N/A"`, `""`, or `"none"`).
5. **No extra keys**: Output must contain ONLY the keys defined above.
6. **No markdown/code fences**: Output must be raw JSON only.
7. **Array consistency**: `items` must always be an array, even if empty.

---

## Example Output

```json
{
  "buyer": "TechStart Inc.",
  "supplier": "Global Office Supplies Ltd.",
  "po_number": "PO-2024-1187",
  "date": "2024-06-01",
  "delivery_date": "2024-06-15",
  "currency": "USD",
  "total": 4250.00,
  "items": [
    {
      "item_name": "Ergonomic Office Chair",
      "quantity": 10.0,
      "unit_price": 350.00
    },
    {
      "item_name": "Standing Desk Converter",
      "quantity": 5.0,
      "unit_price": 150.00
    }
  ]
}
```
