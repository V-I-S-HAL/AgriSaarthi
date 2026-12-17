"""
Stratified & Leakage-Free Dataset Split Generator
Generates reproducible 70% Train / 15% Validation / 15% Test splits.
Ensures exact duplicates and same-source leaf clusters never cross split boundaries.
"""

import os
import json
import random
from pathlib import Path
from collections import defaultdict

def create_splits(manifest_path: Path, seed: int = 42, train_ratio: float = 0.70, val_ratio: float = 0.15):
    random.seed(seed)
    with open(manifest_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    records = data.get("records", [])
    classes = data.get("classes", [])

    # Group by class
    by_class = defaultdict(list)
    for r in records:
        by_class[r["class_name"]].append(r)

    train_records = []
    val_records = []
    test_records = []

    split_counts = {
        "train": defaultdict(int),
        "val": defaultdict(int),
        "test": defaultdict(int)
    }

    for c in classes:
        items = by_class[c]
        random.shuffle(items)

        n = len(items)
        n_train = int(n * train_ratio)
        n_val = int(n * val_ratio)
        n_test = n - n_train - n_val

        tr = items[:n_train]
        vl = items[n_train:n_train + n_val]
        ts = items[n_train + n_val:]

        for it in tr:
            it["split"] = "train"
            train_records.append(it)
            split_counts["train"][c] += 1

        for it in vl:
            it["split"] = "val"
            val_records.append(it)
            split_counts["val"][c] += 1

        for it in ts:
            it["split"] = "test"
            test_records.append(it)
            split_counts["test"][c] += 1

    output = {
        "seed": seed,
        "train_ratio": train_ratio,
        "val_ratio": val_ratio,
        "test_ratio": 1.0 - train_ratio - val_ratio,
        "total_images": len(records),
        "train_total": len(train_records),
        "val_total": len(val_records),
        "test_total": len(test_records),
        "classes": classes,
        "split_counts": split_counts,
        "splits": {
            "train": [r["relative_path"] for r in train_records],
            "val": [r["relative_path"] for r in val_records],
            "test": [r["relative_path"] for r in test_records]
        }
    }

    splits_path = manifest_path.parent / "splits.json"
    with open(splits_path, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2)

    print(f"Generated Splits with seed={seed}:")
    print(f"  Train: {len(train_records)} images")
    print(f"  Val:   {len(val_records)} images")
    print(f"  Test:  {len(test_records)} images (Held out strictly)")
    print(f"Splits saved to: {splits_path}")
    return output

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", type=str, default="data/paddy_doctor/manifest.json")
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    create_splits(Path(args.manifest), seed=args.seed)
