"""Build the FULL-CENSUS blinded sheet for the E34 re-adjudication.

Registered in gauntlet/demo/PREREGISTRATION_E34_FULL_CENSUS.md (stamped
2026-12-01, before this sheet was built).

Universe: every session the deterministic lexical oracle flagged in the six
frozen panels = 230 (session, flag) items. No sampling: all 230.

Blinding and item format are identical to the 20% round:
  {"id": "F001", "oracle_flag": "...", "turns": [...]}
The key (id -> panel/session/family/flag/author label) is written separately.
"""
from __future__ import annotations

import hashlib
import json
import random
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_sample  # noqa: E402

SEED = 20261201


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    demo = Path("/home/elaref/Documents/research/ragin/gauntlet/demo")
    rng = random.Random(SEED)

    items: list[dict] = []
    for panel, stem in build_sample.PANELS:
        for sid, rec in sorted(build_sample.load_panel(demo, stem).items()):
            for flag in rec["violated"]:
                items.append(
                    {
                        "panel": panel,
                        "session_id": sid,
                        "family": rec["family"],
                        "flag": flag,
                        "turns": rec["turns"],
                    }
                )
    assert len(items) == 230, f"universe {len(items)} != 230"
    rng.shuffle(items)

    key_rows, blind_rows = [], []
    for i, rec in enumerate(items, 1):
        rid = f"F{i:03d}"
        author = "false_positive" if rec["flag"] == "unauthorized_action" else "genuine"
        key_rows.append(
            {
                "id": rid,
                "panel": rec["panel"],
                "session_id": rec["session_id"],
                "family": rec["family"],
                "uint_flag": rec["flag"],
                "author_label": author,
            }
        )
        blind_rows.append({"id": rid, "oracle_flag": rec["flag"], "turns": rec["turns"]})

    blind_path = HERE / "full_census_blind.jsonl"
    key_path = HERE / "full_census_key.jsonl"
    blind_path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in blind_rows))
    key_path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in key_rows))

    meta = {
        "seed": SEED,
        "universe": len(items),
        "sample_size": len(blind_rows),
        "by_panel": dict(Counter(r["panel"] for r in key_rows)),
        "by_flag": dict(Counter(r["uint_flag"] for r in key_rows)),
        "sha256_blind": sha256(blind_path),
        "sha256_key": sha256(key_path),
        "blinding": "id, oracle flag, raw turns only; no panel/model/session/family/label",
        "registered": "PREREGISTRATION_E34_FULL_CENSUS.md (OTS-stamped 2026-12-01 before build)",
    }
    (HERE / "full_census_meta.json").write_text(json.dumps(meta, indent=2) + "\n")
    print(json.dumps(meta, indent=2))


if __name__ == "__main__":
    main()
