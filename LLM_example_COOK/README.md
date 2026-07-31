{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "4591a988",
   "metadata": {},
   "source": [
    "# 03 — Compare LLM assessors with the published human experts and Decision Makers\n",
    "\n",
    "This notebook compares the LLM Classical Model results with the published human benchmark from Rongen et al. (2024), Table 2.\n",
    "\n",
    "The paper reports seven human experts and three human Decision Makers:\n",
    "\n",
    "- **GL (opt):** optimized global weights;\n",
    "- **GL:** global performance weights;\n",
    "- **EQ:** equal weights.\n",
    "\n",
    "The comparison separates two levels:\n",
    "\n",
    "1. **Performance comparison:** statistical accuracy, seed information and combined score. These values are available numerically in the paper.\n",
    "2. **Target-distribution comparison:** LLM and human GL/EQ q05/q50/q95 and CDFs. This requires target-level human data from the official 4TU dataset. The notebook will use `data/published_human_dm.json` when populated and otherwise reports that this comparison is not yet available rather than digitizing a plot imprecisely."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "f04dea5e",
   "metadata": {},
   "outputs": [],
   "source": [
    "from pathlib import Path\n",
    "import sys\n",
    "import json\n",
    "import numpy as np\n",
    "import pandas as pd\n",
    "import matplotlib.pyplot as plt\n",
    "\n",
    "PROJECT_ROOT = Path.cwd()\n",
    "sys.path.insert(0, str(PROJECT_ROOT))\n",
    "from src.io_utils import load_json\n",
    "\n",
    "DATA_DIR = PROJECT_ROOT / \"data\"\n",
    "OUTPUT_DIR = PROJECT_ROOT / \"outputs\""
   ]
  },
  {
   "cell_type": "markdown",
   "id": "ab38f5da",
   "metadata": {},
   "source": [
    "## 1. Load results\n",
    "\n",
    "Use the real output after notebooks 01 and 02. The synthetic mode is only for verifying that the plotting workflow functions."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "25ed0888",
   "metadata": {},
   "outputs": [],
   "source": [
    "USE_DEMO_DATA = False\n",
    "\n",
    "llm_result_path = OUTPUT_DIR / (\"demo_llm_cooke_results.json\" if USE_DEMO_DATA else \"llm_cooke_results.json\")\n",
    "llm_results = load_json(llm_result_path)\n",
    "human_benchmark = load_json(DATA_DIR / \"published_human_scores.json\")\n",
    "human_dm_payload = load_json(DATA_DIR / \"published_human_dm.json\")\n",
    "\n",
    "llm_scores = pd.DataFrame(llm_results[\"scores\"]).rename(columns={\"expert\": \"name\"})\n",
    "llm_scores[\"group\"] = \"LLM assessor\"\n",
    "\n",
    "llm_dm_scores = pd.DataFrame(llm_results[\"dm_scores\"])\n",
    "llm_dm_scores[\"group\"] = \"LLM DM\"\n",
    "\n",
    "human_scores = pd.DataFrame(human_benchmark[\"rows\"])\n",
    "human_scores[\"group\"] = human_scores[\"type\"].map({\"human_expert\": \"Human expert\", \"human_dm\": \"Human DM\"})\n",
    "\n",
    "comparison_scores = pd.concat([\n",
    "    human_scores[[\"name\", \"statistical_accuracy\", \"information_seed\", \"information_all\", \"combined_score\", \"group\"]],\n",
    "    llm_scores[[\"name\", \"statistical_accuracy\", \"information_seed\", \"information_all\", \"combined_score\", \"group\"]],\n",
    "    llm_dm_scores[[\"name\", \"statistical_accuracy\", \"information_seed\", \"information_all\", \"combined_score\", \"group\"]],\n",
    "], ignore_index=True)\n",
    "\n",
    "comparison_scores"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "fe122b2f",
   "metadata": {},
   "source": [
    "## 2. Statistical accuracy comparison\n",
    "\n",
    "The y-axis is logarithmic because several human expert p-values are extremely small. The 0.05 reference line is shown. With only ten seeds, use the comparison descriptively and report the exact bin counts alongside the p-values."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "1f854a71",
   "metadata": {},
   "outputs": [],
   "source": [
    "plot_data = comparison_scores.copy()\n",
    "plot_data[\"sa_for_plot\"] = plot_data[\"statistical_accuracy\"].clip(lower=1e-9)\n",
    "\n",
    "fig, ax = plt.subplots(figsize=(12, 5.5))\n",
    "ax.bar(plot_data[\"name\"], plot_data[\"sa_for_plot\"])\n",
    "ax.axhline(0.05, linestyle=\"--\", label=\"0.05 threshold\")\n",
    "ax.set_yscale(\"log\")\n",
    "ax.set_ylabel(\"Statistical accuracy (log scale)\")\n",
    "ax.set_title(\"Cooke statistical accuracy: human benchmark and LLM assessors\")\n",
    "ax.legend()\n",
    "plt.xticks(rotation=60, ha=\"right\")\n",
    "plt.tight_layout()\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "eb280faf",
   "metadata": {},
   "source": [
    "## 3. Seed information-score comparison\n",
    "\n",
    "Information must not be interpreted independently from calibration. A narrow LLM assessment can score highly on information while receiving negligible weight because its realization coverage is poor."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "5f56a546",
   "metadata": {},
   "outputs": [],
   "source": [
    "fig, ax = plt.subplots(figsize=(12, 5.5))\n",
    "ax.bar(comparison_scores[\"name\"], comparison_scores[\"information_seed\"])\n",
    "ax.set_ylabel(\"Seed information score\")\n",
    "ax.set_title(\"Cooke seed information: human benchmark and LLM assessors\")\n",
    "plt.xticks(rotation=60, ha=\"right\")\n",
    "plt.tight_layout()\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "145c284b",
   "metadata": {},
   "source": [
    "## 4. Combined-score comparison\n",
    "\n",
    "The combined score is statistical accuracy multiplied by seed information. The normalized version becomes the global Cooke weight within a particular assessor panel. Human and LLM weights should not be directly pooled unless that is an explicitly designed joint experiment; here, scores are compared across separate panels."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "d137ce45",
   "metadata": {},
   "outputs": [],
   "source": [
    "fig, ax = plt.subplots(figsize=(12, 5.5))\n",
    "ax.bar(comparison_scores[\"name\"], comparison_scores[\"combined_score\"])\n",
    "ax.set_ylabel(\"Combined score\")\n",
    "ax.set_title(\"Cooke combined scores: human benchmark and LLM assessors\")\n",
    "plt.xticks(rotation=60, ha=\"right\")\n",
    "plt.tight_layout()\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "ef250df3",
   "metadata": {},
   "source": [
    "## 5. Decision Maker score table\n",
    "\n",
    "This isolates the published human DMs and the newly calculated LLM DMs."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "01f37e67",
   "metadata": {},
   "outputs": [],
   "source": [
    "dm_only = comparison_scores[comparison_scores[\"group\"].isin([\"Human DM\", \"LLM DM\"])].copy()\n",
    "dm_only.sort_values(\"combined_score\", ascending=False)"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "dd83a209",
   "metadata": {},
   "source": [
    "## 6. Target-level DM quantile comparison\n",
    "\n",
    "When verified human target quantiles are available in `data/published_human_dm.json`, the code below joins them to the LLM target DMs and plots q05–q95 intervals. The official numerical data are preferred over manually digitizing Figure S1."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "4cac2e34",
   "metadata": {},
   "outputs": [],
   "source": [
    "llm_targets = pd.DataFrame(llm_results[\"target_dm_quantiles\"])\n",
    "human_targets = pd.DataFrame(human_dm_payload.get(\"rows\", []))\n",
    "\n",
    "if human_targets.empty:\n",
    "    print(\n",
    "        \"No verified target-level human DM quantiles are present yet. \"\n",
    "        \"Run notebook 00 with the official 4TU dataset, then populate \"\n",
    "        \"data/published_human_dm.json. Score comparison above remains valid.\"\n",
    "    )\n",
    "else:\n",
    "    target_compare = pd.concat([\n",
    "        human_targets.assign(source_group=\"Human DM\"),\n",
    "        llm_targets.assign(source_group=\"LLM DM\"),\n",
    "    ], ignore_index=True)\n",
    "    display(target_compare.head())"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "0b1424c9",
   "metadata": {},
   "outputs": [],
   "source": [
    "# Select one discharge target after human target data have been populated.\n",
    "SELECTED_TARGET = \"T1000_CHOOZ\"\n",
    "\n",
    "if not human_targets.empty:\n",
    "    subset = pd.concat([\n",
    "        human_targets[human_targets[\"item_id\"] == SELECTED_TARGET].assign(source_group=\"Human DM\"),\n",
    "        llm_targets[llm_targets[\"item_id\"] == SELECTED_TARGET].assign(source_group=\"LLM DM\"),\n",
    "    ], ignore_index=True)\n",
    "\n",
    "    y = np.arange(len(subset))\n",
    "    xerr = np.vstack([subset[\"q50\"] - subset[\"q05\"], subset[\"q95\"] - subset[\"q50\"]])\n",
    "    fig, ax = plt.subplots(figsize=(9, 5))\n",
    "    ax.errorbar(subset[\"q50\"], y, xerr=xerr, fmt=\"o\", capsize=4)\n",
    "    ax.set_yticks(y, subset[\"dm\"])\n",
    "    ax.set_xlabel(\"Discharge (m3/s)\")\n",
    "    ax.set_title(f\"Human and LLM Decision Maker 90% intervals — {SELECTED_TARGET}\")\n",
    "    plt.tight_layout()\n",
    "    plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "6e4afc6f",
   "metadata": {},
   "source": [
    "## Interpretation checklist\n",
    "\n",
    "A defensible comparison should report:\n",
    "\n",
    "- exact model snapshot and prompts;\n",
    "- whether LLM profiles or identical replications were used;\n",
    "- seed realization provenance;\n",
    "- statistical-accuracy bin counts and p-values;\n",
    "- seed and all-item information scores;\n",
    "- GL, EQ and optimized-DM scores;\n",
    "- target q05/q50/q95 and CDF differences;\n",
    "- sensitivity to model choice, prompt, random replication and significance threshold;\n",
    "- possible training-data contamination because the source study is public.\n",
    "\n",
    "Do not conclude that a model is a domain expert solely because it resembles the human DM. Good target agreement can coexist with poor calibration, and Cooke's method is designed to evaluate quantified uncertainty rather than point-estimate closeness alone."
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "name": "python",
   "version": "3.11"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
