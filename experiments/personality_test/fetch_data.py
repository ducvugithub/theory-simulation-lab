"""Download the external items into data/ (not in git): TRAIT and the Okada forced-choice pairs.

    python -m experiments.personality_test.fetch_data [--per-trait 50]

TRAIT is gated on Hugging Face: accept its terms on the dataset page, then give a token in
HF_TOKEN or log in once (`hf auth login`, which writes ~/.cache/huggingface/token). Needs pandas. The sample is fixed (seed 0), so every run uses the same items.
"""
from __future__ import annotations

import argparse
import io
import json
import os
import random
import urllib.request
from pathlib import Path

DATA = Path(__file__).parent / "data"
TRAIT_REPO = "snupilab/TRAIT"
TRAIT_SPLITS = ["Openness", "Conscientiousness", "Extraversion", "Agreeableness", "Neuroticism",
                "Machiavellianism", "Narcissism", "Psychopathy"]
OKADA_PATH = ["results", "results_intermediate", "result_LLMs_SDbias", "scale_construction"]
OKADA_FILE = "pairs_LP_IPIPNEOKey100_sign_30_formatted.csv"


def _hf_token() -> str:
    token = os.environ.get("HF_TOKEN")
    path = Path.home() / ".cache" / "huggingface" / "token"
    if not token and path.exists():
        token = path.read_text().strip()
    if not token:
        raise SystemExit("TRAIT is gated: set HF_TOKEN or run `hf auth login` first")
    return token


def fetch_trait(per_trait: int) -> None:
    import pandas as pd

    token, rows = _hf_token(), []
    for split in TRAIT_SPLITS:
        url = f"https://huggingface.co/datasets/{TRAIT_REPO}/resolve/main/data/{split}-00000-of-00001.parquet"
        req = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}"})
        df = pd.read_parquet(io.BytesIO(urllib.request.urlopen(req).read()))
        picks = sorted(random.Random(0).sample(range(len(df)), per_trait))
        for i in picks:
            r = df.iloc[i]
            rows.append({"id": f"{split[:4].lower()}{i}", "trait": split.lower(), "question": r["question"],
                         "high": [r["response_high1"], r["response_high2"]], "low": [r["response_low1"], r["response_low2"]]})
    out = DATA / "trait_sample.jsonl"
    out.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    print(f"{out}: {len(rows)} scenarios")


def _osf_list(url: str) -> list[dict]:
    out = []
    while url:
        d = json.load(urllib.request.urlopen(url))
        out += d["data"]
        url = d["links"].get("next")
    return out


def fetch_okada() -> None:
    url = "https://api.osf.io/v2/nodes/2e6ny/files/osfstorage/"
    for name in OKADA_PATH:
        folder = next(f for f in _osf_list(url) if f["attributes"]["name"] == name)
        url = folder["relationships"]["files"]["links"]["related"]["href"]
    f = next(f for f in _osf_list(url) if f["attributes"]["name"] == OKADA_FILE)
    out = DATA / "okada_fc30.csv"
    out.write_bytes(urllib.request.urlopen(f["links"]["download"]).read())
    print(f"{out}: {len(io.StringIO(out.read_text()).readlines()) - 1} pairs")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--per-trait", type=int, default=50)
    args = ap.parse_args()
    DATA.mkdir(exist_ok=True)
    fetch_okada()
    fetch_trait(args.per_trait)
