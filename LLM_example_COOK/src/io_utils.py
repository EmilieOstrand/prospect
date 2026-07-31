from __future__ import annotations

from pathlib import Path
from typing import Any
import json

import pandas as pd
import requests


def _read_text(source: str | Path) -> str:
    source_str = str(source)
    if source_str.startswith("http://") or source_str.startswith("https://"):
        response = requests.get(source_str, timeout=60)
        response.raise_for_status()
        return response.text
    return Path(source).read_text(encoding="utf-8")


def load_json(source: str | Path) -> Any:
    return json.loads(_read_text(source))


def save_json(payload: Any, target: str | Path) -> None:
    target_path = Path(target)
    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def answers_json_to_frame(payload: dict[str, Any]) -> pd.DataFrame:
    rows: list[dict[str, Any]] = []
    for expert in payload.get("experts", []):
        expert_name = expert.get("name", "unknown")
        model = expert.get("model")
        profile = expert.get("profile")
        for rec in expert.get("assessments", []):
            item_id = rec["item_id"]
            rows.append(
                {
                    "expert": expert_name,
                    "model": model,
                    "profile": profile,
                    "item_id": item_id,
                    "q05": float(rec["q05"]),
                    "q50": float(rec["q50"]),
                    "q95": float(rec["q95"]),
                    "rationale": rec.get("rationale", ""),
                    "kind": "seed" if str(item_id).startswith("T10_") else "target",
                }
            )

    frame = pd.DataFrame(rows)
    if not frame.empty:
        frame = frame.sort_values(["expert", "item_id"]).reset_index(drop=True)
    return frame
