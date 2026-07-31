# Simplified Cooke's Classical Model for LLM Expert Judgment

Three notebooks apply Cooke's Classical Model to assess LLM experts on structured expert judgment tasks and compare them with published human benchmarks.

## Workflow

1. **Notebook 01 — Query LLM Experts:** Query seven LLM assessors (different professional perspectives) on seed and target questions. Requires Azure OpenAI credentials in `.env`.
2. **Notebook 02 — Cooke Analysis:** Score experts, compute Decision Maker weights (GL, EQ, GL-opt), and plot calibration, information, and target CDFs.
3. **Notebook 03 — Compare Human vs LLM:** Compare LLM results against published human expert scores from the paper.

## Setup

```bash
pip install -r requirements.txt
```

Fill `.env` with:
```
OPENAI_API_KEY=<your-key>
AZURE_OPENAI_ENDPOINT=<your-endpoint>
OPENAI_MODEL=gpt-4o
```

## Files

- `questions.json` — Seed (T10) and target (T1000 + factors) questions
- `llm_experts.json` — Seven LLM expert profiles
- `seed_realizations.json` — **Seed realizations (verified values required for proper calibration scoring)**. The default file contains synthetic demonstration values; replace with verified values from the official 4TU dataset before using for real analysis.
- `published_human_scores.json` — Published human benchmark from the paper
- `study_context.md` — Hydrological background for the Meuse basin
- `cooke_classical_model.py` — Cooke's Classical Model implementation
- `io_utils.py` — JSON and DataFrame utilities

## Prompt condition

The default study context represents a minimal baseline. It preserves
the definitions and instructions from the original questionnaire but
does not reproduce all maps, tables, precipitation statistics and
hydrological briefing material supplied to the human experts.

Files placed in `external_data/llm_context/` are appended by Notebook 01
for a briefing-matched experimental condition.

## References

- Rongen, E., Schwanenberg, D., Leijdekors, V., van Deursen, W. P. A., & Bogaard, T. A. (2024). Large language models demonstrate the ability to perform structured expert judgment tasks. *Hydrology and Earth System Sciences*, 28, 2831–2856. https://doi.org/10.5194/hess-28-2831-2024
