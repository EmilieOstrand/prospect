# Oseberg Shale Barrier SEJ (Simplified Cooke Workflow)

Denne mappen er satt opp for samme arbeidsflyt som `simplified_LLM_COOKS_method`, men med shale barrier-case og filer for menneskelige ekspertestimater.

## Innhold

- `01_query_llm_experts.ipynb` - Kjører LLM-assessorer på seed- og target-sporsmal.
- `02_cooke_analysis.ipynb` - Scorer assessorene med Cooke-modellen og lager DM-er.
- `03_compare_human_vs_llm.ipynb` - Sammenligner LLM, human og hybrid.
- `questions.json` - Oseberg shale seed/target-sporsmal (med `item_id` for notebook-kompatibilitet).
- `llm_experts.json` - LLM assessorprofiler for shale barrier.
- `seed_realizations.json` - Seed true values (demoverdier er lagt inn for at notebookene skal kjore).
- `study_context.md` - Felles kontekstprompt for assessorene.
- `Human_expert_information/` - Filer for human-estimater og human benchmark/DM.
- `cooke_classical_model.py`, `io_utils.py` - Kjernekode.
- `requirements.txt` - Python-avhengigheter.

## Viktig

- Verdiene i `seed_realizations.json` er **demoverdier** for at alt skal kjore ut av boksen.
- For reell analyse ma du erstatte demoverdiene med verifiserte seed-realizations.
- Filene i `Human_expert_information/` er templates med eksempelverdier. Bytt disse med faktiske menneske-ekspertestimater.

## Oppstart

```bash
pip install -r requirements.txt
```

Legg inn API-variabler i `.env` (samme format som i `simplified_LLM_COOKS_method`).

## Rekkefolge

1. Kjor `01_query_llm_experts.ipynb` for a lage `outputs/llm_answers.json`.
2. Kjor `02_cooke_analysis.ipynb` for scoring og DM-resultater.
3. Kjor `03_compare_human_vs_llm.ipynb` for sammenligning mot human/hybrid.

## Dependency map

### Kjernekode (brukes av notebookene)

- `io_utils.py`
	- Brukes i notebook 01, 02 og 03.
	- Leser/skriver JSON og flater ut svar til tabellformat.
- `cooke_classical_model.py`
	- Brukes i notebook 02 (og sammenligning i 03).
	- Beregner Cooke-score, vekter og Decision Maker (DM) kvantiler.

### Flyt mellom notebookene

1. `01_query_llm_experts.ipynb`
	 - Input: `questions.json`, `llm_experts.json`, `study_context.md`
	 - Output: `outputs/llm_answers.json`

2. `02_cooke_analysis.ipynb`
	 - Input: `outputs/llm_answers.json`, `seed_realizations.json`, human-filer i `Human_expert_information/`
	 - Output (LLM):
		 - `outputs/cooke_results.json`
		 - `outputs/dm_targets.csv`
		 - `outputs/expert_scores.csv`
	 - Output (human):
		 - `outputs/human_cooke_results.json`
		 - `outputs/human_dm_targets.csv`
		 - `Human_expert_information/published_human_scores.json`

3. `03_compare_human_vs_llm.ipynb`
	 - Input: output-filer fra notebook 02
	 - Formaal: sammenligne LLM vs human score, vekter og DM-resultater.

### Kobling til beslutningsnotebook

`report_internship/Simplified_DM_CDF_Decision_Analysis_Alternative_A_B_English.ipynb` leser DM-kvantiler direkte fra:

- `oseberg_shale_sej/outputs/cooke_results.json` (LLM DM)
- `oseberg_shale_sej/outputs/human_dm_targets.csv` (Human DM)
