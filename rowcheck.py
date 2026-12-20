"""Offline generator and scorer for page-boundary stock lookup. Python 3.9+."""
import argparse
import json
import random
from pathlib import Path

def cases(split):
    rng = random.Random({"dev": 97, "test": 671}[split])
    for i in range(40 if split == "dev" else 120):
        key = f"P{rng.randrange(1000, 9999)}"
        codes = [key + s for s in rng.sample("ABCDEFGH", 6)]
        qty = rng.sample(range(1, 100), 6)
        pages = []
        for page in range(2):
            reverse = bool(page) if split == "test" else False
            sep = (" | " if i % 2 else "   ") if split == "dev" else (" ; " if i % 2 else "\t")
            def fmt(a,b):
                return sep.join((b,a) if reverse else (a,b))
            pages.append("\n".join([f"Page {page+1}",fmt("SKU","Units")] +
                                    [fmt(codes[j],str(qty[j])) for j in range(page*3,page*3+3)]))
        target = i % 2 + 2
        query = key+"Z" if i % 5 == 0 else codes[target]
        answer = "MISSING" if query not in codes else str(qty[codes.index(query)])
        if i % 4 >= 2:
            pages.reverse()
        yield {"id":f"{split}-{i:03}", "pages":pages, "sku":query}, answer

def score(split, predictions):
    rows = list(cases(split))
    if set(predictions) != {case["id"] for case,_ in rows}:
        raise ValueError("Supply exactly one entry per case ID")
    counts = dict(correct=0, wrong_units=0, false_match=0, missed=0)
    for case, expected in rows:
        value = str(predictions[case["id"]]).strip()
        if value == expected:
            counts["correct"] += 1
        elif expected == "MISSING":
            counts["false_match"] += 1
        elif value == "MISSING":
            counts["missed"] += 1
        else:
            counts["wrong_units"] += 1
    return counts

def read_predictions(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError("Duplicate prediction ID")
    return dict(pairs)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("split",choices=["dev","test"])
    parser.add_argument("--score",type=Path)
    args = parser.parse_args()
    if args.score:
        print(json.dumps(score(args.split,json.loads(args.score.read_text(encoding="utf-8"),
                                                   object_pairs_hook=read_predictions))))
    else:
        for item,_ in cases(args.split):
            print(json.dumps(item))

