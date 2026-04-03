# Final Report: Structured Output Fine-Tuning for Document Extraction

## Project Summary

This project fine-tuned Llama-3.2-3B-Instruct using LoRA to extract structured JSON from unstructured business documents (invoices and purchase orders). The core challenge was not accuracy — the base model largely understood document contents — but **consistency**: producing machine-parseable JSON that strictly adheres to a predefined schema every single time.

## When Prompt Engineering Works

Prompt engineering is effective when the model's failure mode is superficial. Adding schema definitions to the prompt (V1) eliminated markdown fences in most cases. Adding one-shot examples (V2) fixed key naming for straightforward documents. For simple, well-formatted inputs where the base model is "almost right," prompt engineering is a fast, zero-cost intervention. It works best when the model's pretraining priors align with the target schema and only minor corrections are needed.

## When Fine-Tuning Is Necessary

Fine-tuning becomes essential when the model's pretraining priors conflict with the target schema. In our evaluation, Document 14 (a landscaping invoice) consistently mapped to `services`/`rate`/`grand_total` despite explicit prompt instructions prohibiting those keys. No prompt — including V3 with negative examples and key prohibitions — could override this behavior. The model's learned association between "landscaping services" and specific JSON key patterns is embedded in its weights, and only weight updates can override it. Fine-tuning is also necessary when you need **100% parse success**, not 70% — the difference between a demo and a production pipeline.

## Key Insight: Consistency vs. Accuracy

The most important finding is that **consistency and accuracy are separate problems**. The base model achieved ~82% key accuracy on average — it usually knew what information to extract. But only 20% of its outputs were actually usable in an automated pipeline because of formatting issues (fences, prose), type mismatches (int vs float), and schema deviations (inventing key names). After fine-tuning, both metrics reached 100%, but the dramatic improvement was in consistency: every output follows the exact same structure, uses the exact same key names, and is parseable by `json.loads()` without post-processing.

## Why Structured Output Requires Fine-Tuning

Instruction-tuned LLMs are optimized for human readability, not machine readability. They add markdown formatting, conversational framing, and "helpful" explanations because that's what their RLHF training rewarded. Structured output requires the opposite: rigid, deterministic, schema-compliant responses with zero variability. This is fundamentally at odds with the model's default behavior, and prompt engineering alone cannot reliably suppress it. Fine-tuning on 80 carefully curated examples — with consistent schema, correct types, and zero formatting artifacts — was sufficient to realign the model's output behavior from "helpful assistant" to "JSON extraction engine." The result: **20% → 100% parse success rate** with a 13M-parameter LoRA adapter requiring only 25 minutes of training.
