from __future__ import annotations

from pathlib import Path
from typing import Any
import json

import pandas as pd


def load_json(source: str | Path) -> Any:
    """Load JSON from file path."""
    return json.loads(Path(source).read_text(encoding="utf-8"))


def save_json(payload: Any, target: str | Path) -> None:
    """Save payload as JSON to target path (creates parent directories if needed)."""
    target_path = Path(target)
    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def answers_json_to_frame(payload: dict[str, Any]) -> pd.DataFrame:
    """Flatten LLM expert answers JSON into a DataFrame (expert, item_id, q05, q50, q95)."""
    rows: list[dict[str, Any]] = []
    for expert in payload.get("experts", []):
        for rec in expert.get("assessments", []):
            rows.append({
                "expert": expert["name"],
                "model": expert.get("model"),
                "item_id": rec["item_id"],
                "q05": float(rec["q05"]),
                "q50": float(rec["q50"]),
                "q95": float(rec["q95"]),
            })
    frame = pd.DataFrame(rows)
    if not frame.empty:
        frame = frame.sort_values(["expert", "item_id"]).reset_index(drop=True)
    return frame
