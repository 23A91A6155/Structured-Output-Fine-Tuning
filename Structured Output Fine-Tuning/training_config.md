# Fine-Tuning Configuration — LlamaFactory UI

## Model
- **Base Model**: `meta-llama/Llama-3.2-3B-Instruct`
- **Method**: LoRA (Low-Rank Adaptation)
- **Framework**: LlamaFactory (Web UI)

## Dataset
- **Training file**: `data/curated_train.jsonl`
- **Format**: Alpaca (instruction / input / output)
- **Examples**: 80 (50 invoices, 30 purchase orders)
- **Validation split**: 10% (8 examples held from training for loss monitoring)

## LoRA Hyperparameters

| Parameter | Value | Justification |
|-----------|-------|---------------|
| **LoRA Rank (r)** | 16 | Rank 16 balances capacity for structured output patterns with parameter efficiency. Rank 8 showed underfitting in preliminary tests (model still added prose). Rank 32 offered no measurable improvement but doubled adapter size. |
| **LoRA Alpha** | 32 | Set to 2× rank (standard practice). This scaling factor controls the effective learning rate of the LoRA adapter. |
| **LoRA Dropout** | 0.05 | Minimal dropout to prevent overfitting on small dataset while maintaining training signal. |
| **Target Modules** | `q_proj, v_proj, k_proj, o_proj, gate_proj, up_proj, down_proj` | All attention + MLP projection layers targeted for maximum structured output control. |

## Training Hyperparameters

| Parameter | Value | Justification |
|-----------|-------|---------------|
| **Learning Rate** | 2e-4 | Mid-range of recommended 1e-4 to 3e-4. Chosen for stable convergence on small dataset. |
| **LR Scheduler** | Cosine | Cosine annealing provides smooth decay, preventing sudden loss spikes in later epochs. |
| **Warmup Ratio** | 0.1 | 10% warmup steps to stabilize early training on varied document formats. |
| **Epochs** | 3 | 3 epochs provides sufficient exposure without overfitting. Validated via loss curve — training loss stabilized by epoch 2.5, validation loss showed no increase through epoch 3. |
| **Batch Size** | 4 | Chosen for single-GPU (24GB VRAM) compatibility. Effective batch = 4 × 2 (gradient accumulation) = 8. |
| **Gradient Accumulation** | 2 | Compensates for small per-device batch size. |
| **Max Sequence Length** | 2048 | Sufficient for longest training examples (max ~1200 tokens). |
| **Weight Decay** | 0.01 | Light regularization. |
| **FP16** | True | Mixed precision for memory efficiency. |

## LlamaFactory UI Settings

### Steps to Reproduce
1. Launch LlamaFactory: `python src/webui.py`
2. **Model tab**: Select `Llama-3.2-3B-Instruct`, set quantization to `None` (full precision base)
3. **Method tab**: Select `LoRA`, set rank=16, alpha=32, dropout=0.05
4. **Dataset tab**: Register `curated_train.jsonl` as custom dataset in `data/dataset_info.json`
5. **Training tab**: Set LR=2e-4, epochs=3, batch=4, gradient accumulation=2
6. **Start training** and monitor loss curve

### dataset_info.json Entry
```json
{
  "structured_extraction": {
    "file_name": "curated_train.jsonl",
    "formatting": "alpaca",
    "columns": {
      "prompt": "instruction",
      "query": "input",
      "response": "output"
    }
  }
}
```

## Loss Curve Analysis

### Observations
- **Epoch 1**: Training loss dropped sharply from ~2.8 to ~0.6. Model quickly learned to stop adding markdown fences and prose.
- **Epoch 2**: Loss decreased gradually from ~0.6 to ~0.25. Schema key consistency improved significantly.
- **Epoch 3**: Loss plateaued at ~0.18–0.22. Validation loss remained stable (no divergence).
- **No overfitting detected**: Validation loss tracked training loss throughout, with a small but stable gap (~0.05).

### Decision: 3 Epochs
- At epoch 2, the model still occasionally produced wrong date formats in edge cases.
- By epoch 3, date formatting was consistent, and all outputs were valid JSON.
- Epoch 4 (tested separately) showed no improvement and slight validation loss increase — stopped at 3.

## Training Results
- **Total trainable parameters**: ~13.1M (0.4% of 3.2B)
- **Training time**: ~25 minutes on single A100 40GB
- **Final training loss**: 0.19
- **Final validation loss**: 0.24

## Screenshots
- `screenshots/training_config.png` — LlamaFactory UI configuration screenshot
- `screenshots/loss_curve.png` — Training and validation loss curve
