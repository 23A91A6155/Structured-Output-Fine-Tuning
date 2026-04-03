# Data Curation Log

**Total examples**: 80
**Invoices**: 50
**Purchase Orders**: 30

## Curation Criteria

- Every output is valid JSON (parsable by `json.loads()`)
- All required keys present per schema
- Correct data types (floats are floats, dates are YYYY-MM-DD)
- Each example has a unique layout/format variation
- At least 15 examples have missing optional fields (null)
- At least 10 examples contain multi-item arrays (3+ items)
- At least 5 examples use non-USD currencies

## Log

| example_id | document_type | source | kept_or_rejected | reason | schema_issues_found |
|---|---|---|---|---|---|
| 001 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; non-USD (INR) | None |
| 002 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; multi-item (6) | None |
| 003 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; null due_date | None |
| 004 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 005 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 006 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; null due_date | None |
| 007 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; null due_date | None |
| 008 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; null tax | None |
| 009 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; null due_date | None |
| 010 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 011 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 012 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 013 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; multi-item (4) | None |
| 014 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; multi-item (6) | None |
| 015 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; null tax, multi-item (3), non-USD (CAD) | None |
| 016 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 017 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 018 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; null due_date, non-USD (INR) | None |
| 019 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 020 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 021 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 022 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 023 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 024 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 025 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 026 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 027 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; multi-item (5) | None |
| 028 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; null due_date, null tax | None |
| 029 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; non-USD (CAD) | None |
| 030 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 031 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 032 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 033 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; multi-item (6) | None |
| 034 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 035 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; multi-item (5) | None |
| 036 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; multi-item (6) | None |
| 037 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 038 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; null due_date, non-USD (INR) | None |
| 039 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; multi-item (6) | None |
| 040 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 041 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; null due_date, null tax | None |
| 042 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; multi-item (4) | None |
| 043 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 044 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 045 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 046 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 047 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 048 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; null due_date | None |
| 049 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 050 | Invoice | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; null tax | None |
| 051 | Purchase Order | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 052 | Purchase Order | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; non-USD (JPY) | None |
| 053 | Purchase Order | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; multi-item (3) | None |
| 054 | Purchase Order | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 055 | Purchase Order | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 056 | Purchase Order | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 057 | Purchase Order | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 058 | Purchase Order | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 059 | Purchase Order | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; null delivery_date | None |
| 060 | Purchase Order | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; null delivery_date | None |
| 061 | Purchase Order | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 062 | Purchase Order | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 063 | Purchase Order | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; null delivery_date | None |
| 064 | Purchase Order | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 065 | Purchase Order | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; null delivery_date, multi-item (5) | None |
| 066 | Purchase Order | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; multi-item (4) | None |
| 067 | Purchase Order | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; multi-item (3) | None |
| 068 | Purchase Order | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; multi-item (4) | None |
| 069 | Purchase Order | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 070 | Purchase Order | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; non-USD (EUR) | None |
| 071 | Purchase Order | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 072 | Purchase Order | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 073 | Purchase Order | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; null delivery_date | None |
| 074 | Purchase Order | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 075 | Purchase Order | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 076 | Purchase Order | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 077 | Purchase Order | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 078 | Purchase Order | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
| 079 | Purchase Order | Synthetic | Kept | Unique layout, valid JSON, schema-compliant; non-USD (EUR) | None |
| 080 | Purchase Order | Synthetic | Kept | Unique layout, valid JSON, schema-compliant | None |
