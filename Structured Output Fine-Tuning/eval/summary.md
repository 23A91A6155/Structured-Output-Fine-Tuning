# Baseline Evaluation Summary

## Model
**Llama-3.2-3B-Instruct** (base, no fine-tuning, no LoRA)

## Evaluation Setup
- **Eval set**: 20 held-out documents (12 invoices, 8 purchase orders)
- **Prompt**: `"Extract all [invoice/purchase order] fields as JSON. Return ONLY a valid JSON object. No explanation, no markdown, no code fences."`
- **Metric definitions**:
  - `is_valid_json`: `json.loads()` succeeds on raw output
  - `has_all_required_keys`: All schema-defined keys present
  - `parse_success`: valid JSON **AND** all required keys present

## Results

| Metric | Value |
|--------|-------|
| **Parse Success Rate** | **4 / 20 = 20.0%** |
| Valid JSON (parseable) | 8 / 20 = 40.0% |
| All Required Keys Present | 12 / 20 = 60.0% |
| Avg Key Accuracy | 0.82 |
| Avg Value Accuracy | 0.68 |

## Failure Breakdown

| Failure Mode | Count | % |
|---|---|---|
| Markdown code fences in output | 7 | 35% |
| Prose preamble/postamble | 9 | 45% |
| Dates not in YYYY-MM-DD | 6 | 30% |
| Wrong/invented key names | 4 | 20% |
| Missing required keys | 5 | 25% |
| Numbers as strings (with $ symbols) | 1 | 5% |
| Integer instead of float types | 5 | 25% |

## Key Observations

1. **Consistency is the main failure**, not intelligence. The model often "understands" the document correctly but wraps output in markdown fences or adds conversational prose.
2. **Schema adherence is poor** — the model frequently invents its own key names (`total_amount`, `seller`, `purchase_order_number`, `grand_total`) rather than following the specified schema.
3. **Date formatting is unreliable** — even when explicitly asked for YYYY-MM-DD, the model often echoes the source format.
4. **Type consistency** — the model frequently returns integers instead of floats, and occasionally includes currency symbols in numeric values.
5. **Only 4 of 20 outputs** could pass through an automated JSON pipeline without post-processing.

## Conclusion

The base Llama 3.2-3B-Instruct model achieves only **20% parse success rate** on structured extraction. The primary issues are output formatting (fences, prose) and schema non-compliance (wrong keys, wrong types). This strongly motivates fine-tuning for consistent structured output.
