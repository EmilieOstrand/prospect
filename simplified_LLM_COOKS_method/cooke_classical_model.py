from __future__ import annotations

from dataclasses import dataclass
from typing import Any
import math

import numpy as np
import pandas as pd
from scipy.stats import chi2


PROBABILITIES = np.array([0.05, 0.45, 0.45, 0.05], dtype=float)


@dataclass
class ExpertJudgment:
    """Container for a single expert's name and quantile assessments by item_id."""
    name: str
    assessments: dict[str, tuple[float, float, float]]


def experts_from_long_dataframe(frame: pd.DataFrame) -> list[ExpertJudgment]:
    """Convert long-format DataFrame (expert, item_id, q05, q50, q95) to ExpertJudgment list."""
    experts: list[ExpertJudgment] = []
    for expert_name, sub in frame.groupby("expert"):
        assessments: dict[str, tuple[float, float, float]] = {}
        for _, row in sub.iterrows():
            assessments[str(row["item_id"])] = (
                float(row["q05"]),
                float(row["q50"]),
                float(row["q95"]),
            )
        experts.append(ExpertJudgment(name=str(expert_name), assessments=assessments))
    return experts


class CookeClassicalModel:
    """Implements Cooke's Classical Model for expert judgment aggregation."""
    
    def __init__(
        self,
        experts: list[ExpertJudgment],
        seed_realizations: dict[str, float],
        seed_item_ids: list[str],
        target_item_ids: list[str],
        overshoot: float = 0.10,
    ) -> None:
        """Initialize model with experts, seed realizations, and item groupings."""
        self.experts = experts
        self.seed_realizations = {k: float(v) for k, v in seed_realizations.items()}
        self.seed_item_ids = list(seed_item_ids)
        self.target_item_ids = list(target_item_ids)
        self.overshoot = float(overshoot)

    def _bins_for_expert(self, expert: ExpertJudgment) -> np.ndarray:
        """Count seed realizations in each calibration bin (below q05, q05-q50, q50-q95, above q95)."""
        counts = np.zeros(4, dtype=float)
        for item_id in self.seed_item_ids:
            q05, q50, q95 = expert.assessments[item_id]
            value = self.seed_realizations[item_id]
            if value < q05:
                counts[0] += 1
            elif value < q50:
                counts[1] += 1
            elif value < q95:
                counts[2] += 1
            else:
                counts[3] += 1
        return counts

    def _statistical_accuracy(self, counts: np.ndarray) -> float:
        """Compute p-value (chi-square test) for calibration across bins."""
        n = float(np.sum(counts))
        observed = counts / n
        mask = observed > 0
        info = float(np.sum(observed[mask] * np.log(observed[mask] / PROBABILITIES[mask])))
        statistic = 2.0 * n * info
        return float(1.0 - chi2.cdf(statistic, df=3))

    def _intrinsic_range(self, item_id: str) -> float:
        lows = []
        highs = []
        for expert in self.experts:
            q05, _, q95 = expert.assessments[item_id]
            lows.append(q05)
            highs.append(q95)
        if item_id in self.seed_realizations:
            lows.append(self.seed_realizations[item_id])
            highs.append(self.seed_realizations[item_id])
        lo = float(min(lows))
        hi = float(max(highs))
        width = max(hi - lo, 1e-12)
        return width * (1.0 + self.overshoot)

    def _information_for_items(self, expert: ExpertJudgment, item_ids: list[str]) -> float:
        """Compute average information score (log ratio of intrinsic range to expert interval)."""
        terms = []
        for item_id in item_ids:
            q05, _, q95 = expert.assessments[item_id]
            span = max(float(q95 - q05), 1e-12)
            intrinsic = self._intrinsic_range(item_id)
            terms.append(math.log(intrinsic / span))
        return float(np.mean(terms)) if terms else 0.0

    def score_table(self, alpha: float = 0.0) -> pd.DataFrame:
        """Compute Classical Model scores (calibration, information, combined) for each expert."""
        rows = []
        for expert in self.experts:
            bins = self._bins_for_expert(expert)
            sa = self._statistical_accuracy(bins)
            info_seed = self._information_for_items(expert, self.seed_item_ids)
            info_all = self._information_for_items(expert, self.seed_item_ids + self.target_item_ids)
            combined_unthresholded = sa * info_seed
            combined_score = combined_unthresholded if sa >= alpha else 0.0
            rows.append(
                {
                    "expert": expert.name,
                    "statistical_accuracy": sa,
                    "information_all": info_all,
                    "information_seed": info_seed,
                    "combined_unthresholded": combined_unthresholded,
                    "combined_score": combined_score,
                    "bin_below_q05": int(bins[0]),
                    "bin_q05_q50": int(bins[1]),
                    "bin_q50_q95": int(bins[2]),
                    "bin_above_q95": int(bins[3]),
                }
            )

        frame = pd.DataFrame(rows).set_index("expert")
        total = float(frame["combined_score"].sum())
        if total > 0:
            frame["weight"] = frame["combined_score"] / total
        else:
            frame["weight"] = 1.0 / len(frame)
        return frame

    def weights(self, alpha: float = 0.0, equal: bool = False) -> dict[str, float]:
        """Compute normalized expert weights from combined scores (with optional threshold and equal weighting)."""
        if equal:
            n = len(self.experts)
            return {e.name: 1.0 / n for e in self.experts}
        scores = self.score_table(alpha=alpha)
        total = float(scores["combined_score"].sum())
        if total <= 0:
            raise ValueError("No assessor passed the requested threshold; all weights are zero.")
        return {name: float(w) for name, w in scores["weight"].to_dict().items()}

    def _weighted_quantiles(self, item_id: str, weights: dict[str, float]) -> tuple[float, float, float]:
        total = float(sum(weights.values()))
        if total <= 0:
            raise ValueError("Weights must sum to a positive value.")
        q05 = q50 = q95 = 0.0
        for expert in self.experts:
            if expert.name not in weights:
                continue
            w = float(weights[expert.name]) / total
            e_q05, e_q50, e_q95 = expert.assessments[item_id]
            q05 += w * e_q05
            q50 += w * e_q50
            q95 += w * e_q95
        return float(q05), float(q50), float(q95)

    def decision_maker_expert(self, name: str, weights: dict[str, float], item_ids: list[str]) -> ExpertJudgment:
        """Create a virtual expert (Decision Maker) by pooling quantiles using given weights."""
        assessments = {item_id: self._weighted_quantiles(item_id, weights) for item_id in item_ids}
        return ExpertJudgment(name=name, assessments=assessments)

    def score_virtual_expert(self, expert: ExpertJudgment, include_all: bool = True) -> dict[str, Any]:
        """Score a virtual expert (e.g., Decision Maker pooled quantiles) using same metrics as real experts."""
        bins = self._bins_for_expert(expert)
        sa = self._statistical_accuracy(bins)
        info_seed = self._information_for_items(expert, self.seed_item_ids)
        info_all = (
            self._information_for_items(expert, self.seed_item_ids + self.target_item_ids)
            if include_all
            else info_seed
        )
        return {
            "statistical_accuracy": sa,
            "information_all": info_all,
            "information_seed": info_seed,
            "combined_score": sa * info_seed,
            "bin_below_q05": int(bins[0]),
            "bin_q05_q50": int(bins[1]),
            "bin_q50_q95": int(bins[2]),
            "bin_above_q95": int(bins[3]),
        }

    def optimize_alpha(self) -> dict[str, Any]:
        """Find optimal statistical accuracy threshold (alpha) that maximizes Decision Maker combined score."""
        candidate_alphas = sorted({0.0, *[float(v) for v in self.score_table(alpha=0.0)["statistical_accuracy"].tolist()]})
        best = None
        for alpha in candidate_alphas:
            try:
                w = self.weights(alpha=alpha)
            except ValueError:
                continue
            dm = self.decision_maker_expert("DM", w, self.seed_item_ids)
            score = self.score_virtual_expert(dm, include_all=False)
            current = {"alpha": float(alpha), "weights": w, "score": score}
            if best is None or current["score"]["combined_score"] > best["score"]["combined_score"]:
                best = current
        if best is None:
            best = {"alpha": 0.0, "weights": self.weights(equal=True), "score": {"combined_score": 0.0}}
        return {"candidates": candidate_alphas, "best": best}

    def dm_summary(self, item_ids: list[str], weights: dict[str, float], dm_name: str) -> pd.DataFrame:
        """Return Decision Maker target quantiles as a DataFrame."""
        rows = []
        for item_id in item_ids:
            q05, q50, q95 = self._weighted_quantiles(item_id, weights)
            rows.append({"dm": dm_name, "item_id": item_id, "q05": q05, "q50": q50, "q95": q95})
        return pd.DataFrame(rows)

    @staticmethod
    def _expert_cdf(x: np.ndarray, q05: float, q50: float, q95: float) -> np.ndarray:
        span = max(q95 - q05, 1e-9)
        x_nodes = np.array([q05 - 0.5 * span, q05, q50, q95, q95 + 0.5 * span], dtype=float)
        y_nodes = np.array([0.0, 0.05, 0.50, 0.95, 1.0], dtype=float)
        return np.interp(x, x_nodes, y_nodes, left=0.0, right=1.0)

    def decision_maker_cdf(self, item_id: str, weights: dict[str, float], points: int = 500) -> tuple[np.ndarray, np.ndarray, list[str]]:
        """Compute pooled CDF for a target item from weighted expert quantiles."""
        quantiles = []
        for expert in self.experts:
            q05, _, q95 = expert.assessments[item_id]
            quantiles.extend([q05, q95])
        lo = float(min(quantiles))
        hi = float(max(quantiles))
        span = max(hi - lo, 1e-9)
        x = np.linspace(lo - 0.5 * span, hi + 0.5 * span, points)

        total = float(sum(weights.values()))
        if total <= 0:
            raise ValueError("Weights must sum to a positive value.")

        pooled = np.zeros_like(x)
        for expert in self.experts:
            w = float(weights.get(expert.name, 0.0)) / total
            if w == 0:
                continue
            q05, q50, q95 = expert.assessments[item_id]
            pooled += w * self._expert_cdf(x, q05, q50, q95)

        return x, pooled, ["piecewise_linear"]
