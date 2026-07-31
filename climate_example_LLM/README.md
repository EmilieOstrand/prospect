# Climate SEJ (LLM) Workflow

This folder contains a compact Structured Expert Judgment workflow using 3 LLM assessors and 5/50/95 quantiles.

## Files

- `LLM_climate_SEJ_generator.ipynb`
  - Generates LLM quantile elicitation responses.
  - Output: `outputs/climate_sej/llm_seed_quantiles.csv`.
- `Class_example_expert_judgment_climate.ipynb`
  - Runs Cooke-style scoring and pooled PWDM analysis.
  - Uses the generated quantile file.
- `climate_sej_questions.csv`
  - The 16 seed questions with context and references.
- `seed_true_values_template.csv`
  - Template for known seed true values (`question_id,true_value`).
- `class_example_expert_judgment_climate.csv`
  - Dependence-elicitation question sheet (separate from quantile scoring).

## Quick Start

1. Open `LLM_climate_SEJ_generator.ipynb`.
2. Set `RUN_API = True` in Cell 3 when ready.
3. Run the notebook to generate `outputs/climate_sej/llm_seed_quantiles.csv`.
4. Fill `seed_true_values_template.csv` with numeric true values when available.
5. Open `Class_example_expert_judgment_climate.ipynb` and run all cells.

## Notes

- The generator uses 3 assessors to reduce runtime.
- Quantile format is strictly `q05 <= q50 <= q95`.
- If true values are missing, the analysis notebook falls back to a temporary consensus score.
