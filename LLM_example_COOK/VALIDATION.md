# Three-LLM Cooke Classical Model experiment — Meuse River

This project reproduces the structured expert judgment workflow used in:

> Rongen, G., Morales-Nápoles, O., & Kok, M. (2024). *Using the classical model for structured expert judgment to estimate extremes: a case study of discharges in the Meuse River*. Hydrology and Earth System Sciences, 28, 2831–2848. DOI: `10.5194/hess-28-2831-2024`.

It asks three independent LLM assessors the paper's ten seed questions, ten T1000 discharge targets, and six downstream-factor targets. The six factor items follow the final paper's 10-year/1000-year split; the paper explains that this split was introduced during the elicitation even though the static supplement shows one factor table per location. It then scores the LLM assessors with Cooke's Classical Model and constructs LLM global-weight and equal-weight Decision Makers.

## Important data limitation

The project does **not** guess the ten seed realizations. The published article supplies the question set and human performance scores, but a verified realization vector and exact target-level human DM quantiles must be extracted from the official 4TU archive. Notebook `00_prepare_official_data.ipynb` downloads or scans that archive, including optional direct loading of Excalibur `.dtt/.rls` pairs through ANDURYL, and keeps the answer key separate from the LLM prompts. Real Cooke scoring stops when any realization is missing.

Synthetic demonstration files are included only to test that the code and graphs run. They must not be reported as Meuse results.

## Notebook order

1. **`00_prepare_official_data.ipynb`**  
   Validates the questionnaire, obtains/scans the official 4TU files, and creates the verified seed-realization input. It can also locate candidate human expert tables.

2. **`01_query_three_llm_experts.ipynb`**  
   Calls the OpenAI Responses API for three independent assessor profiles. Structured Outputs return q05, q50, q95, and a short rationale for every item. The answer key is never loaded here. It supports a question-only baseline or a briefing-matched condition using files in `external_data/llm_context/`.

3. **`02_cooke_model_llm.ipynb`**  
   Uses the object-oriented implementation in `src/cooke_classical_model.py` to calculate statistical accuracy, information, combined scores, weights, calibration-bin plots, target CDFs, and LLM Decision Makers.

4. **`03_compare_llm_with_paper.ipynb`**  
   Compares LLM scores with the exact human expert and DM scores published in Table 2. It also compares target quantiles when verified human target-level data have been added.

## Installation

Create a virtual environment and install the requirements:

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
```

For direct reading of Excalibur `.dtt/.rls` case files:

```bash
pip install -r requirements-optional.txt
```

Copy the environment template:

```bash
cp .env.example .env
```

On Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Then edit `.env` and set `OPENAI_API_KEY`. Keep `.env` out of Git; `.gitignore` already excludes it.

## Matching the original information condition

The human experts received a hydrological briefing containing catchment overview information, land use, river profiles, time-of-concentration information, subcatchment area/soil information, and precipitation statistics. The project does not fabricate those inputs. Add faithful `.md`, `.txt`, `.csv`, or `.json` exports to `external_data/llm_context/`; notebook 01 appends them to every prompt and records their filenames and SHA-256 hash.

Without those files, the run is explicitly labeled a **question-only baseline** and should not be described as an exact replication of the human information condition. Never add seed realizations, human answers, scores, weights, or Decision Maker outputs to the prompt context.

## API execution

In notebook 01, set:

```python
RUN_API = True
```

The notebook makes six API calls: seed and target batches for each of three LLM assessors. It records model IDs, response IDs, UTC times, profiles, quantiles, rationales, prompt-condition files and a context SHA-256 hash in `outputs/llm_answers.json`.

For a strict repeated-run experiment rather than different professional perspectives, replace the three profile texts in `data/llm_experts.json` with identical wording and treat each call as an independent replication.

## GitHub JSON files

The configuration files are plain JSON and can be stored in GitHub. `src/io_utils.py` can read either local files or raw GitHub URLs. For example:

```python
QUESTIONS_SOURCE = "https://raw.githubusercontent.com/OWNER/REPO/main/data/questions.json"
EXPERTS_SOURCE = "https://raw.githubusercontent.com/OWNER/REPO/main/data/llm_experts.json"
```

Never upload `.env`, API keys, or unredacted private data.

## Cooke implementation

The object-oriented implementation, aligned with the paper and the TU Delft SEJ course sequence, includes:

- q05/q50/q95 validation;
- empirical four-bin vector `p = (0.05, 0.45, 0.45, 0.05)`;
- chi-square statistical-accuracy p-value;
- item-specific intrinsic ranges with 10% overshoot;
- seed and all-item information scores;
- significance-thresholded global weights;
- equal weights;
- optimized significance threshold;
- metalog-based linear pools, with an explicitly reported monotone fallback;
- scoring of a Decision Maker as a virtual assessor;
- target q05/q50/q95 tables and CDFs.

The paper used metalog distributions to turn three elicited percentiles into smooth expert PDFs before linear pooling. The simpler class notebook supplied by the user used piecewise-linear CDFs; this project follows the paper's metalog choice while retaining a fallback for invalid numerical fits.

## Outputs

After a real run, the main outputs are:

```text
outputs/llm_answers.json
outputs/llm_answers.csv
outputs/llm_scores.csv
outputs/llm_cooke_results.json
outputs/llm_dm_targets.csv
```

The comparison notebook reads `data/published_human_scores.json`, which contains the paper's numerical Table 2 benchmark.

## Validation

The project includes synthetic data and automated tests:

```bash
pytest -q
```

All notebooks were execution-tested with API calls disabled; the Cooke and comparison notebooks were also execution-tested using the explicitly synthetic demonstration inputs.

## Interpretation warning

Because the paper and supporting materials are public, a modern LLM may have encountered them during training. Disabling web tools and withholding the answer key prevents direct lookup during the API call but cannot guarantee that model training was uncontaminated. Report the experiment as an evaluation of observed LLM uncertainty-elicitation behavior, not as a perfect test on unseen knowledge.
