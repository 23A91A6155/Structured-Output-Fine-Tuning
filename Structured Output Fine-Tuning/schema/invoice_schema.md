# Invoice Schema Definition

## Overview
This schema defines the required JSON structure for extracting invoice data from unstructured business documents. All outputs MUST conform strictly to this schema.

---

## Required Keys

| Key | Type | Format / Constraint | When Missing |
|-----|------|---------------------|--------------|
| `vendor` | `string` | Company/person name. No abbreviations unless present in source. | `null` |
| `invoice_number` | `string` | Alphanumeric. Preserve original formatting (hyphens, prefixes). | `null` |
| `date` | `string` | `YYYY-MM-DD` (ISO 8601 date). Must be converted from any source format. | `null` |
| `due_date` | `string \| null` | `YYYY-MM-DD` or `null` if not present. | `null` |
| `currency` | `string` | 3-letter ISO 4217 code (e.g., `USD`, `EUR`, `INR`, `GBP`, `JPY`). | `"USD"` (default) |
| `subtotal` | `float` | Decimal number. No currency symbols. Must be numeric, not string. | `0.0` |
| `tax` | `float \| null` | Decimal number or `null` if not listed. | `null` |
| `total` | `float` | Decimal number. Must be numeric, not string. | `0.0` |
| `line_items` | `array` | Array of line item objects (see below). Minimum 1 item expected. | `[]` |

---

## Line Item Object Schema

Each object inside `line_items` MUST have:

| Key | Type | Format / Constraint | When Missing |
|-----|------|---------------------|--------------|
| `description` | `string` | Item/service description. Preserve original wording. | `"Unknown Item"` |
| `quantity` | `float` | Numeric quantity. Integer values expressed as float (e.g., `2.0`). | `1.0` |
| `unit_price` | `float` | Price per unit. No currency symbols. Must be numeric. | `0.0` |

---

## Format Rules

1. **Dates**: Always `YYYY-MM-DD`. Convert from `MM/DD/YYYY`, `DD-Mon-YYYY`, `Month DD, YYYY`, etc.
2. **Numbers**: Always JSON numeric types (`float`). Never strings like `"$1,200.00"` — use `1200.00`.
3. **Currency**: Always 3-letter uppercase ISO 4217 code.
4. **Null handling**: Use JSON `null` (not `"null"`, `"N/A"`, `""`, or `"none"`).
5. **No extra keys**: Output must contain ONLY the keys defined above.
6. **No markdown/code fences**: Output must be raw JSON only.
7. **Array consistency**: `line_items` must always be an array, even if empty.

---

## Example Output

```json
{
  "vendor": "Acme Corp",
  "invoice_number": "INV-2024-0042",
  "date": "2024-03-15",
  "due_date": "2024-04-15",
  "currency": "USD",
  "subtotal": 1500.00,
  "tax": 135.00,
  "total": 1635.00,
  "line_items": [
    {
      "description": "Web Development Services",
      "quantity": 40.0,
      "unit_price": 37.50
    }
  ]
}
```
