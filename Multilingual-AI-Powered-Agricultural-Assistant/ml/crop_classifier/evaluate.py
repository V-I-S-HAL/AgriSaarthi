"""
Strict Test-Set Evaluation and Artifact Generator
Evaluates the trained checkpoint on the untouched test split.
Computes:
- Top-1 Accuracy, Macro F1, Macro Precision, Macro Recall
- Per-class metrics (precision, recall, f1, support)
- Confusion Matrix
- Model size & latency metrics
"""

import os
import sys
import json
import time
from pathlib import Path
import torch
from torch.utils.data import DataLoader
from torchvision import transforms
from PIL import Image
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score, f1_score

from model import get_crop_classifier
from train import PaddyDataset, get_transforms, get_device

def evaluate_model(checkpoint_path: Path, data_dir: Path, output_dir: Path):
    device = get_device()
    print(f"Loading checkpoint from: {checkpoint_path} onto {device}...")

    checkpoint = torch.load(checkpoint_path, map_location=device, weights_only=False)
    classes = checkpoint["classes"]

    model = get_crop_classifier(num_classes=len(classes), pretrained=False)
    model.load_state_dict(checkpoint["model_state_dict"])
    model.to(device)
    model.eval()

    splits_file = data_dir / "splits.json"
    with open(splits_file, "r") as f:
        splits_data = json.load(f)

    test_paths = splits_data["splits"]["test"]
    _, val_transform = get_transforms()
    test_dataset = PaddyDataset(data_dir, test_paths, transform=val_transform)

    print(f"Evaluating on {len(test_dataset)} untouched test images...")
    test_loader = DataLoader(test_dataset, batch_size=32, shuffle=False)

    all_preds = []
    all_targets = []
    latencies = []

    with torch.no_grad():
        for images, labels in test_loader:
            images = images.to(device)
            t0 = time.time()
            outputs = model(images)
            latencies.append((time.time() - t0) / images.size(0))
            _, preds = outputs.max(1)
            all_preds.extend(preds.cpu().numpy())
            all_targets.extend(labels.numpy())

    top1_acc = accuracy_score(all_targets, all_preds)
    macro_f1 = f1_score(all_targets, all_preds, average="macro", zero_division=0)
    cm = confusion_matrix(all_targets, all_preds).tolist()
    cr = classification_report(all_targets, all_preds, target_names=classes, output_dict=True, zero_division=0)

    model_size_mb = checkpoint_path.stat().st_size / (1024 * 1024)
    avg_latency_ms = (sum(latencies) / len(latencies)) * 1000 if latencies else 0.0

    report = {
        "checkpoint": str(checkpoint_path.name),
        "test_samples_evaluated": len(test_dataset),
        "top1_accuracy": round(float(top1_acc), 4),
        "macro_f1": round(float(macro_f1), 4),
        "average_latency_ms": round(float(avg_latency_ms), 2),
        "model_size_mb": round(float(model_size_mb), 2),
        "classes": classes,
        "classification_report": cr,
        "confusion_matrix": cm
    }

    output_dir.mkdir(parents=True, exist_ok=True)
    report_path = output_dir / "evaluation_report.json"
    with open(report_path, "w") as f:
        json.dump(report, f, indent=2)

    print("\n================ EVALUATION RESULTS ================")
    print(f"Top-1 Accuracy:     {top1_acc * 100:.2f}%")
    print(f"Macro F1 Score:     {macro_f1:.4f}")
    print(f"Average Latency:    {avg_latency_ms:.2f} ms per image")
    print(f"Model Checkpoint:   {model_size_mb:.2f} MB")
    print("\nPer-Class Breakdown:")
    for c in classes:
        metrics = cr.get(c, {})
        print(f"  {c:25s} | Prec: {metrics.get('precision', 0):.3f} | Recall: {metrics.get('recall', 0):.3f} | F1: {metrics.get('f1-score', 0):.3f} | Support: {metrics.get('support', 0)}")
    print("====================================================\n")
    print(f"Report written to: {report_path}")
    return report

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--checkpoint", type=str, default="ml/crop_classifier/checkpoints/best_mobilenet_v3.pt")
    parser.add_argument("--data-dir", type=str, default="data/paddy_doctor")
    parser.add_argument("--output-dir", type=str, default="ml/crop_classifier/evaluation")
    args = parser.parse_args()

    evaluate_model(Path(args.checkpoint), Path(args.data_dir), Path(args.output_dir))
