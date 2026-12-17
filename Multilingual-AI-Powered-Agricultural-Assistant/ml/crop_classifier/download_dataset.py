"""
Dataset Downloader & Unpacker for Paddy Doctor (Tamil Nadu Rice Field Dataset)
Source: anthony2261/paddy-disease-classification (Hugging Face / Paddy Doctor Tirunelveli collection)
License: Research & Non-commercial Agricultural Evaluation
"""

import os
import sys
import json
import io
import urllib.request
import hashlib
from pathlib import Path
from tqdm import tqdm
from PIL import Image

BASE_DIR = Path(__file__).resolve().parent.parent.parent
DEFAULT_DATA_DIR = BASE_DIR / "data" / "paddy_doctor"

PARQUET_FILES = [
    {
        "url": "https://huggingface.co/datasets/anthony2261/paddy-disease-classification/resolve/main/data/train-00000-of-00002-a929229f3aaf7166.parquet",
        "filename": "train-00000-of-00002.parquet",
        "expected_size": 402377855
    },
    {
        "url": "https://huggingface.co/datasets/anthony2261/paddy-disease-classification/resolve/main/data/train-00001-of-00002-4c2a20b9469e90df.parquet",
        "filename": "train-00001-of-00002.parquet",
        "expected_size": 413967008
    }
]

CLASS_NAMES = [
    "bacterial_leaf_blight",
    "bacterial_leaf_streak",
    "bacterial_panicle_blight",
    "blast",
    "brown_spot",
    "dead_heart",
    "downy_mildew",
    "hispa",
    "normal",
    "tungro"
]

def download_file(url: str, dest_path: Path):
    dest_path.parent.mkdir(parents=True, exist_ok=True)
    if dest_path.exists() and dest_path.stat().st_size > 1000000:
        print(f"File already downloaded: {dest_path.name} ({dest_path.stat().st_size / (1024*1024):.2f} MB)")
        return
    
    print(f"Downloading {url} to {dest_path}...")
    req = urllib.request.Request(url, headers={"User-Agent": "AgriSaarthi-DatasetDownloader/1.0"})
    with urllib.request.urlopen(req) as resp, open(dest_path, "wb") as out_f:
        total_size = int(resp.headers.get("Content-Length", 0))
        with tqdm(total=total_size, unit="B", unit_scale=True, desc=dest_path.name) as pbar:
            while True:
                chunk = resp.read(65536)
                if not chunk:
                    break
                out_f.write(chunk)
                pbar.update(len(chunk))

def unpack_and_extract(parquet_dir: Path, output_dir: Path, max_samples_per_class: int = None):
    try:
        import pyarrow.parquet as pq
    except ImportError:
        print("pyarrow not installed. Please install via: pip install pyarrow")
        sys.exit(1)

    images_dir = output_dir / "images"
    images_dir.mkdir(parents=True, exist_ok=True)

    records = []
    class_counts = {c: 0 for c in CLASS_NAMES}
    corrupt_count = 0

    parquet_files = sorted(parquet_dir.glob("*.parquet"))
    if not parquet_files:
        print(f"No parquet files found in {parquet_dir}")
        return

    print(f"Unpacking {len(parquet_files)} parquet files...")
    sample_idx = 0

    for p_path in parquet_files:
        print(f"Reading {p_path.name}...")
        table = pq.read_table(p_path)
        pydict = table.to_pydict()
        n_rows = len(pydict["label"])

        for i in tqdm(range(n_rows), desc=f"Extracting {p_path.name}"):
            label_id = pydict["label"][i]
            if label_id < 0 or label_id >= len(CLASS_NAMES):
                continue
            class_name = CLASS_NAMES[label_id]

            if max_samples_per_class and class_counts[class_name] >= max_samples_per_class:
                continue

            # Extract image bytes
            img_dict = pydict["image"][i]
            img_bytes = img_dict.get("bytes") if isinstance(img_dict, dict) else img_dict

            if not img_bytes:
                corrupt_count += 1
                continue

            try:
                img = Image.open(io.BytesIO(img_bytes))
                img.verify()
                img = Image.open(io.BytesIO(img_bytes)) # Reopen after verify
                width, height = img.size
                channels = len(img.getbands())
            except Exception:
                corrupt_count += 1
                continue

            sha256 = hashlib.sha256(img_bytes).hexdigest()
            filename = f"paddy_{label_id}_{sample_idx:06d}.jpg"
            target_class_dir = images_dir / class_name
            target_class_dir.mkdir(parents=True, exist_ok=True)
            target_file = target_class_dir / filename

            if not target_file.exists():
                img.convert("RGB").save(target_file, "JPEG", quality=92)

            variety_id = pydict.get("variety", [None])[i]
            age = pydict.get("age", [None])[i]

            records.append({
                "image_id": filename,
                "relative_path": f"images/{class_name}/{filename}",
                "class_id": label_id,
                "class_name": class_name,
                "variety_id": variety_id,
                "age": age,
                "width": width,
                "height": height,
                "channels": channels,
                "sha256": sha256
            })

            class_counts[class_name] += 1
            sample_idx += 1

    manifest = {
        "dataset_name": "Paddy Doctor (Tirunelveli, Tamil Nadu Field Collection)",
        "source": "anthony2261/paddy-disease-classification (Hugging Face) / paddydoc.github.io",
        "total_extracted": len(records),
        "corrupt_skipped": corrupt_count,
        "classes": CLASS_NAMES,
        "class_counts": class_counts,
        "records": records
    }

    manifest_path = output_dir / "manifest.json"
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)

    print("\nExtraction Complete!")
    print(f"Total Usable Images: {len(records)}")
    print(f"Corrupt Images Skipped: {corrupt_count}")
    print("Class Distribution:")
    for c, cnt in class_counts.items():
        print(f"  {c:25s}: {cnt}")
    print(f"Manifest saved to: {manifest_path}")

def main():
    import argparse
    parser = argparse.ArgumentParser(description="Download and prepare Paddy Doctor dataset")
    parser.add_argument("--data-dir", type=str, default=str(DEFAULT_DATA_DIR), help="Output directory")
    parser.add_argument("--max-per-class", type=int, default=None, help="Cap samples per class for quick testing")
    args = parser.parse_args()

    data_dir = Path(args.data_dir)
    parquet_dir = data_dir / "parquet"
    parquet_dir.mkdir(parents=True, exist_ok=True)

    print("=== Step 1: Downloading Parquet files ===")
    for pf in PARQUET_FILES:
        dest = parquet_dir / pf["filename"]
        download_file(pf["url"], dest)

    print("\n=== Step 2: Unpacking & Validating Images ===")
    unpack_and_extract(parquet_dir, data_dir, max_samples_per_class=args.max_per_class)

if __name__ == "__main__":
    main()
