# Prompt Engineering Iterations

## Objective
Test whether prompt engineering alone can fix the 3 worst baseline failures (Documents 8, 10, 14) without fine-tuning.

---

## Baseline Prompt (V0)
```
Extract all invoice fields as JSON. Return ONLY a valid JSON object. No explanation, no markdown, no code fences.
```
**Result**: Failed on all 3 documents (wrong keys, wrong format, prose preamble).

---

## Prompt V1 — Schema in Prompt

```
Extract structured data from the following document. Return ONLY a valid JSON object.

RULES:
- No markdown, no code fences, no explanation
- Use EXACTLY these keys for invoices: vendor, invoice_number, date, due_date, currency, subtotal, tax, total, line_items
- Use EXACTLY these keys for purchase orders: buyer, supplier, po_number, date, delivery_date, currency, total, items
- line_items must have: description, quantity, unit_price
- items must have: item_name, quantity, unit_price
- Dates must be YYYY-MM-DD
- Numbers must be floats (e.g., 1.0 not 1)
- Missing fields must be null

Document:
{input}
```

---

## Prompt V2 — Schema + One-Shot Example

```
Extract structured data from the following document as JSON.

SCHEMA (use EXACTLY these keys):
Invoice: {"vendor": str, "invoice_number": str, "date": "YYYY-MM-DD", "due_date": "YYYY-MM-DD or null", "currency": "ISO-3", "subtotal": float, "tax": float or null, "total": float, "line_items": [{"description": str, "quantity": float, "unit_price": float}]}
Purchase Order: {"buyer": str, "supplier": str, "po_number": str, "date": "YYYY-MM-DD", "delivery_date": "YYYY-MM-DD or null", "currency": "ISO-3", "total": float, "items": [{"item_name": str, "quantity": float, "unit_price": float}]}

EXAMPLE:
Input: "Invoice from ABC Corp, No. 123, Date: Jan 5, 2024, Due: Feb 5, 2024, USD. Widget x10 @$5.00. Subtotal $50, Tax $4, Total $54"
Output: {"vendor": "ABC Corp", "invoice_number": "123", "date": "2024-01-05", "due_date": "2024-02-05", "currency": "USD", "subtotal": 50.0, "tax": 4.0, "total": 54.0, "line_items": [{"description": "Widget", "quantity": 10.0, "unit_price": 5.0}]}

RULES:
- Return ONLY the JSON object, nothing else
- No markdown, no prose, no fences

Document:
{input}
```

---

## Prompt V3 — Schema + Negative Examples + Chain-of-Thought Suppression

```
You are a JSON extraction engine. You output ONLY raw JSON. Never output markdown, never add explanations.

TASK: Parse the document below into a JSON object using the EXACT schema specified.

FOR INVOICES use keys: vendor, invoice_number, date, due_date, currency, subtotal, tax, total, line_items
FOR PURCHASE ORDERS use keys: buyer, supplier, po_number, date, delivery_date, currency, total, items
line_items objects: description, quantity, unit_price
items objects: item_name, quantity, unit_price

CRITICAL RULES:
1. Output starts with { and ends with }
2. No text before or after the JSON
3. Dates: YYYY-MM-DD format ONLY
4. Numbers: always floats (1.0 not 1)
5. Missing values: null
6. DO NOT use: "seller", "purchase_order_number", "total_amount", "qty", "price", "rate"
7. DO NOT wrap in ```json``` or any markdown

WRONG: {"seller": "X", "purchase_order_number": "Y"}
RIGHT: {"supplier": "X", "po_number": "Y"}

Document:
{input}
```
