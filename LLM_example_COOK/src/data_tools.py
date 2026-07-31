from __future__ import annotations

from pathlib import Path
from typing import Any
import io
import json
import sqlite3
import zipfile

import pandas as pd
import requests


DEFAULT_DATASET_URL = "https://data.4tu.nl/api/datasets/a6333b17-bab2-476f-a636-61244b5c6f9e"


def download_official_dataset(external_dir: str | Path) -> list[Path]:
    external = Path(external_dir)
    external.mkdir(parents=True, exist_ok=True)

    meta = requests.get(DEFAULT_DATASET_URL, timeout=90)
    meta.raise_for_status()
    payload = meta.json()

    downloaded: list[Path] = []
    for f in payload.get("files", []):
        url = f.get("url")
        name = f.get("name") or Path(url).name
        if not url:
            continue
        out = external / name
        if out.exists() and out.stat().st_size > 0:
            downloaded.append(out)
            continue
        r = requests.get(url, timeout=300)
        r.raise_for_status()
        out.write_bytes(r.content)
        downloaded.append(out)
    return downloaded


def unpack_archives(external_dir: str | Path) -> list[Path]:
    external = Path(external_dir)
    unpacked: list[Path] = []
    for zip_path in external.rglob("*.zip"):
        target = zip_path.with_suffix("")
        if not target.exists():
            target.mkdir(parents=True, exist_ok=True)
            with zipfile.ZipFile(zip_path, "r") as zf:
                zf.extractall(target)
        unpacked.append(target)
    return unpacked


def candidate_files(external_dir: str | Path) -> list[Path]:
    external = Path(external_dir)
    allowed = {".csv", ".xlsx", ".xls", ".json", ".sqlite", ".db", ".dtt", ".rls"}
    return [p for p in external.rglob("*") if p.is_file() and p.suffix.lower() in allowed]


def _normalize_item_id(label: str) -> str:
    return label.strip().upper().replace(" ", "_").replace("-", "_")


def scan_for_seed_realizations(external_dir: str | Path) -> pd.DataFrame:
    item_tokens = [
        "CHAUDFONTAINE", "CHOOZ", "GENDRON", "MARTINRIVE", "SALZINNES",
        "TABREUX", "MEMBRE", "STAH", "MEERSSEN", "GOCH",
    ]
    value_tokens = {"realization", "observed", "true", "measurement", "answer", "value"}

    rows: list[dict[str, Any]] = []
    for path in candidate_files(external_dir):
        suffix = path.suffix.lower()
        try:
            if suffix == ".csv":
                frames = [("csv", pd.read_csv(path))]
            elif suffix in {".xlsx", ".xls"}:
                xls = pd.ExcelFile(path)
                frames = [(sheet, pd.read_excel(path, sheet_name=sheet)) for sheet in xls.sheet_names]
            elif suffix == ".json":
                obj = json.loads(path.read_text(encoding="utf-8"))
                if isinstance(obj, list):
                    frames = [("json", pd.DataFrame(obj))]
                elif isinstance(obj, dict):
                    frames = [(key, pd.DataFrame(val)) for key, val in obj.items() if isinstance(val, list)]
                else:
                    frames = []
            elif suffix in {".sqlite", ".db"}:
                frames = []
                with sqlite3.connect(path) as con:
                    tables = pd.read_sql_query("SELECT name FROM sqlite_master WHERE type='table'", con)["name"].tolist()
                    for table in tables:
                        frames.append((table, pd.read_sql_query(f"SELECT * FROM '{table}'", con)))
            else:
                continue
        except Exception:
            continue

        for frame_name, df in frames:
            cols = [str(c) for c in df.columns]
            col_map = {c.lower(): c for c in cols}
            value_cols = [col_map[k] for k in col_map if any(tok in k for tok in value_tokens)]
            if not value_cols:
                continue
            for idx, row in df.iterrows():
                row_text = " ".join(str(v) for v in row.values).upper()
                for token in item_tokens:
                    if token in row_text:
                        for value_col in value_cols:
                            value = pd.to_numeric(row.get(value_col), errors="coerce")
                            if pd.notna(value):
                                rows.append(
                                    {
                                        "item_hint": token,
                                        "value": float(value),
                                        "file": str(path),
                                        "table_or_sheet": frame_name,
                                        "column": str(value_col),
                                        "row_index": int(idx),
                                    }
                                )
    return pd.DataFrame(rows)


def scan_for_expert_quantiles(external_dir: str | Path) -> pd.DataFrame:
    rows: list[dict[str, Any]] = []
    for path in candidate_files(external_dir):
        if path.suffix.lower() != ".csv":
            continue
        try:
            df = pd.read_csv(path)
        except Exception:
            continue
        lower_cols = {str(c).lower(): str(c) for c in df.columns}
        if not ({"q05", "q50", "q95"} <= set(lower_cols.keys())):
            continue
        for _, row in df.iterrows():
            rows.append(
                {
                    "expert": row.get(lower_cols.get("expert", "expert"), ""),
                    "item_id": row.get(lower_cols.get("item_id", "item_id"), ""),
                    "q05": row.get(lower_cols["q05"]),
                    "q50": row.get(lower_cols["q50"]),
                    "q95": row.get(lower_cols["q95"]),
                    "source_file": str(path),
                }
            )
    return pd.DataFrame(rows)


def excalibur_cases(external_dir: str | Path) -> list[tuple[Path, Path]]:
    external = Path(external_dir)
    dtt = {p.with_suffix(""): p for p in external.rglob("*.dtt")}
    rls = {p.with_suffix(""): p for p in external.rglob("*.rls")}
    keys = sorted(set(dtt).intersection(rls))
    return [(dtt[k], rls[k]) for k in keys]


def load_excalibur_case(dtt_path: str | Path, rls_path: str | Path) -> dict[str, Any]:
    try:
        import anduryl  # type: ignore
    except Exception as exc:
        raise ImportError("ANDURYL is not installed. Install with: pip install anduryl==1.2.2") from exc

    case = anduryl.read_excalibur_case(str(dtt_path), str(rls_path))
    return {
        "items": pd.DataFrame(case.get("items", [])),
        "experts": pd.DataFrame(case.get("experts", [])),
    }


def suggest_meuse_item_mapping(raw_item_ids: pd.Series) -> pd.DataFrame:
    known = {
        "CHAUDFONTAINE": "T10_CHAUDFONTAINE",
        "CHOOZ": "T10_CHOOZ",
        "GENDRON": "T10_GENDRON",
        "MARTINRIVE": "T10_MARTINRIVE",
        "SALZINNES": "T10_SALZINNES",
        "TABREUX": "T10_TABREUX",
        "MEMBRE": "T10_MEMBRE",
        "STAH": "T10_STAH",
        "MEERSSEN": "T10_MEERSSEN",
        "GOCH": "T10_GOCH",
    }
    rows = []
    for raw in raw_item_ids.fillna("").astype(str):
        key = _normalize_item_id(raw)
        best = ""
        for token, item_id in known.items():
            if token in key:
                best = item_id
                break
        rows.append({"raw_item_id": raw, "suggested_item_id": best})
    return pd.DataFrame(rows)
