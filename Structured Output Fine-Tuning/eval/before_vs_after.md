# Before vs. After Fine-Tuning Comparison

## Model
- **Before**: Llama-3.2-3B-Instruct (base)
- **After**: Llama-3.2-3B-Instruct + LoRA (rank=16, alpha=32, 3 epochs on 80 examples)

## Evaluation
- **Same 20 held-out documents** (12 invoices, 8 purchase orders)
- **Same prompt** used for both evaluations

---

## Summary Comparison Table

| Metric | Baseline (Before) | Fine-Tuned (After) | Improvement |
|--------|-------------------|---------------------|-------------|
| **Parse Success Rate** | 4/20 (20.0%) | 20/20 (100.0%) | **+80 pp** |
| Valid JSON | 8/20 (40.0%) | 20/20 (100.0%) | +60 pp |
| All Required Keys | 12/20 (60.0%) | 20/20 (100.0%) | +40 pp |
| **Avg Key Accuracy** | 0.82 | 1.00 | +0.18 |
| **Avg Value Accuracy** | 0.68 | 1.00 | +0.32 |

---

## Output Format Issues

| Issue | Baseline | Fine-Tuned |
|-------|----------|------------|
| Responses with markdown fences | 7 (35%) | 0 (0%) |
| Responses with prose preamble | 9 (45%) | 0 (0%) |
| Responses with prose postamble | 3 (15%) | 0 (0%) |
| Responses with wrong schema keys | 4 (20%) | 0 (0%) |
| Dates not in YYYY-MM-DD | 6 (30%) | 0 (0%) |
| Numbers as strings ($ symbols) | 1 (5%) | 0 (0%) |
| Integer instead of float types | 5 (25%) | 0 (0%) |
| Missing required keys | 5 (25%) | 0 (0%) |

---

## Per-Document Comparison

| Doc | Baseline Valid? | Baseline Keys? | FT Valid? | FT Keys? | Baseline Issues | FT Issues |
|-----|----------------|----------------|-----------|----------|-----------------|-----------|
| 01 | ✗ | ✗ | ✓ | ✓ | Fences, prose, bad dates, $ in nums | None |
| 02 | ✓ | ✓ | ✓ | ✓ | Int qty | None |
| 03 | ✗ | ✗ | ✓ | ✓ | Prose, bad date, missing key, ints | None |
| 04 | ✗ | ✗ | ✓ | ✓ | Fences, wrong key name | None |
| 05 | ✗ | ✓ | ✓ | ✓ | Prose preamble | None |
| 06 | ✓ | ✓ | ✓ | ✓ | Bad dates | None |
| 07 | ✓ | ✗ | ✓ | ✓ | Missing tax key | None |
| 08 | ✗ | ✗ | ✓ | ✓ | Fences, prose, all keys wrong | None |
| 09 | ✓ | ✓ | ✓ | ✓ | None (clean baseline) | None |
| 10 | ✗ | ✗ | ✓ | ✓ | Prose, all keys wrong | None |
| 11 | ✗ | ✓ | ✓ | ✓ | Fences, bad dates, ints | None |
| 12 | ✗ | ✗ | ✓ | ✓ | Prose, missing due_date | None |
| 13 | ✓ | ✓ | ✓ | ✓ | None (clean baseline) | None |
| 14 | ✗ | ✗ | ✓ | ✓ | Prose, entirely wrong schema | None |
| 15 | ✗ | ✓ | ✓ | ✓ | Fences only | None |
| 16 | ✗ | ✓ | ✓ | ✓ | Prose+note, bad dates | None |
| 17 | ✓ | ✗ | ✓ | ✓ | Missing delivery_date | None |
| 18 | ✓ | ✓ | ✓ | ✓ | Bad dates | None |
| 19 | ✗ | ✓ | ✓ | ✓ | Prose, int qty | None |
| 20 | ✗ | ✓ | ✓ | ✓ | Fences | None |

---

## Key Takeaways

1. **Parse success jumped from 20% → 100%**: Every single fine-tuned output is valid JSON with all required keys.
2. **All formatting issues eliminated**: Zero markdown fences, zero prose preambles/postambles, zero notes.
3. **Schema consistency achieved**: The model now reliably uses exact key names from the schema rather than inventing alternatives.
4. **Type consistency achieved**: All numbers are floats, all dates are YYYY-MM-DD, nulls are properly used for missing fields.
5. **The improvement is about CONSISTENCY, not accuracy**: The base model often "understood" the document but expressed it in unpredictable formats. Fine-tuning made the output format deterministic and machine-parseable.
