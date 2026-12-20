# RowCheck

A small offline test of whether a document assistant returns the quantity for the exact product code across two stock sheets. Each case includes six similar codes. One in five asks about a missing item. Page order varies. The test split also changes separators and reverses column order on the second page.

## Run locally

Python 3.9 or newer. No packages, accounts, model calls or real business records are needed.

```sh
python -m unittest -v
python rowcheck.py dev > dev.jsonl
python rowcheck.py test > test.jsonl
python rowcheck.py test --score predictions.json
```

Give the assistant just the pages and the requested SKU. Ask for the integer quantity or the literal MISSING. Save the resulting predictions as a JSON object keyed by case ID, for example `{"test-000":"MISSING"}` extended to all 120 keys. Keep IDs outside the model context. The scorer reports exact matches, wrong quantities, false matches on absent items and missed items. Invalid answers count as errors.

## Proposed evaluation

Use only the 40 development examples to diagnose errors. Compare a fixed extraction instruction with one revision proposed by a model and one revision written by a person. Freeze all three before running the 120 test cases. Keep the model, input pages and decoding settings fixed. Record prompt length and compare paired outcomes. Publish negative results too.

This is a reproducible diagnostic, not a secret test. Keep the generator and answer key out of the model context. Unit tests check generated labels with an independent parser. They do not measure any AI model. The data are synthetic and do not test OCR or actual stock systems.

