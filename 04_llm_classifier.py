"""
Step 4: LLM classifier (Gemini, free tier).

- The prompt (the "spec") lives in prompts/ (v1, v2, ...) so it can be reviewed
  like a product document and versioned.
- Free tier allows only 20 requests per day per model, so reviews go in batches
  of 25 and results are saved after every batch: a re-run skips reviews already labelled.
- Output is forced into a fixed JSON shape, so every review gets a valid label.
- temperature=0: as repeatable as possible.
- Reviews are public Play Store text; reviewer names were never collected.

Usage:
  python 04_llm_classifier.py <input.csv> <output.csv> <prompt.md>
  e.g. python 04_llm_classifier.py data/test150_labels.csv data/pred_gemini_v2.csv prompts/classifier_v2.md
  (input needs columns n, text; labels in the input are NOT sent)
"""
import json
import os
import sys
import time
from enum import Enum

import pandas as pd
from google import genai
from google.genai import types
from pydantic import BaseModel

MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.8-flash")
BATCH = int(os.environ.get("GEMINI_BATCH", "25"))  # free tier: 20 requests/day/model, so bigger batches


class Category(str, Enum):
    TXN = "TXN"; LOGIN = "LOGIN"; APP = "APP"; ADS = "ADS"; OFFER = "OFFER"
    PRICE = "PRICE"; FRAUD = "FRAUD"; SUPPORT = "SUPPORT"; FEATURE = "FEATURE"; NONISSUE = "NONISSUE"


class Severity(str, Enum):
    HIGH = "HIGH"; MEDIUM = "MEDIUM"; LOW = "LOW"; NONE = "NONE"


class Fit(str, Enum):
    good = "good"; poor = "poor"


class Label(BaseModel):
    # Field order matters: the model writes the reason first, then decides.
    n: int
    reason: str
    category: Category
    severity: Severity
    fit: Fit


def label_batch(client, batch, prompt):
    reviews = "\n\n".join(f"Review {r.n}:\n{' '.join(str(r.text).split())}" for r in batch.itertuples())
    for attempt in range(3):
        try:
            resp = client.models.generate_content(
                model=MODEL,
                contents=reviews,
                config=types.GenerateContentConfig(
                    system_instruction=prompt,
                    temperature=0,
                    response_mime_type="application/json",
                    response_schema=list[Label],
                ),
            )
            return json.loads(resp.text)
        except Exception as e:  # rate limits etc.
            if "PerDay" in str(e):
                raise SystemExit("Daily free-tier quota used up for this model. Progress is saved; re-run tomorrow.")
            wait = 20 * (attempt + 1)
            print(f"  retry in {wait}s: {str(e)[:120]}")
            time.sleep(wait)
    raise RuntimeError("batch failed after retries")


if __name__ == "__main__":
    src, dst, prompt_path = sys.argv[1], sys.argv[2], sys.argv[3]
    prompt = open(prompt_path, encoding="utf-8").read()
    df = pd.read_csv(src)[["n", "text"]]
    done = pd.read_csv(dst) if os.path.exists(dst) else pd.DataFrame(columns=["n"])
    todo = df[~df.n.isin(done.n)]
    print(f"{len(done)} already labelled, {len(todo)} to go, model {MODEL}, batch {BATCH}")
    client = genai.Client()
    for i in range(0, len(todo), BATCH):
        batch = todo.iloc[i:i + BATCH]
        res = pd.DataFrame(label_batch(client, batch, prompt)).rename(columns={
            "category": "pred_category", "severity": "pred_severity", "fit": "pred_fit", "reason": "pred_reason"})
        res = res[res.n.isin(batch.n)]  # ignore any numbers the model invented
        res["model"] = MODEL
        done = pd.concat([done, res]).drop_duplicates("n")
        done.to_csv(dst, index=False, encoding="utf-8")  # save after every batch
        print(f"labelled {len(done)}/{len(df)}")
        time.sleep(4)
    missing = set(df.n) - set(done.n)
    if missing:
        print(f"WARNING: no label for {sorted(missing)}; re-run to retry them")
    print(f"Saved {dst} using {MODEL} and {prompt_path}")
