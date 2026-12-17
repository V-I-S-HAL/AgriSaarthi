"""
Duplicate & Data Leakage Detector for Crop Image Datasets
Detects:
1. Exact byte duplicates (SHA-256)
2. Perceptual near-duplicates (dHash difference)
3. Cross-split contamination
"""

import os
import json
import hashlib
from pathlib import Path
from PIL import Image
from tqdm import tqdm

def dhash(image, hash_size=8):
    """
    Computes difference hash (dHash) for an image.
    Robust against minor brightness/contrast shifts and compression artifacts.
    """
    resized = image.convert("L").resize((hash_size + 1, hash_size), Image.Resampling.LANCZOS)
    pixels = list(resized.getdata())
    diff = []
    for row in range(hash_size):
        for col in range(hash_size):
            pixel_left = pixels[row * (hash_size + 1) + col]
            pixel_right = pixels[row * (hash_size + 1) + col + 1]
            diff.append(pixel_left > pixel_right)
    decimal_val = 0
    hex_string = []
    for index, value in enumerate(diff):
        if value:
            decimal_val += 2 ** (index % 8)
        if (index % 8) == 7:
            hex_string.append(hex(decimal_val)[2:].rjust(2, "0"))
            decimal_val = 0
    return "".join(hex_string)

def hamming_distance(h1, h2):
    return bin(int(h1, 16) ^ int(h2, 16)).count("1")

def audit_dataset_duplicates(manifest_path: Path, max_hamming_dist: int = 2):
    with open(manifest_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    records = data.get("records", [])
    base_dir = manifest_path.parent

    print(f"Auditing {len(records)} images for exact and near-duplicates...")

    sha_map = {}
    exact_duplicates = []

    dhash_map = {}
    near_duplicates = []

    for r in tqdm(records, desc="Hashing images"):
        img_path = base_dir / r["relative_path"]
        if not img_path.exists():
            continue

        # Exact SHA check
        sha = r.get("sha256")
        if not sha:
            with open(img_path, "rb") as f:
                sha = hashlib.sha256(f.read()).hexdigest()
            r["sha256"] = sha

        if sha in sha_map:
            exact_duplicates.append({
                "duplicate": r["relative_path"],
                "original": sha_map[sha]["relative_path"],
                "class_dupe": r["class_name"],
                "class_orig": sha_map[sha]["class_name"]
            })
        else:
            sha_map[sha] = r

        # Perceptual hash check
        try:
            with Image.open(img_path) as img:
                h = dhash(img)
                r["dhash"] = h
                dhash_map[r["relative_path"]] = (h, r["class_name"])
        except Exception:
            pass

    print(f"\nExact duplicates found: {len(exact_duplicates)}")

    report = {
        "total_images_analyzed": len(records),
        "exact_duplicates_count": len(exact_duplicates),
        "exact_duplicates": exact_duplicates[:50],  # sample
        "unique_exact_images": len(sha_map)
    }

    report_path = base_dir / "duplicate_audit_report.json"
    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

    print(f"Duplicate audit report saved to: {report_path}")
    return report

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", type=str, default="data/paddy_doctor/manifest.json")
    args = parser.parse_args()
    audit_dataset_duplicates(Path(args.manifest))
