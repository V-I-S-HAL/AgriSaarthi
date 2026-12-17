"""
Training Pipeline for Paddy Doctor MobileNetV3-Small Classifier
Includes:
- MPS / CUDA / CPU automatic detection
- Data augmentations (training only)
- Validation tracking (Loss, Top-1 Accuracy, Macro F1)
- Best checkpoint saving and checkpoint recovery
- Smoke-test mode for fast pipeline verification
"""

import os
import sys
import json
import time
from pathlib import Path
import torch
import torch.nn as nn
from torch.utils.data import Dataset, DataLoader
from torchvision import transforms
from PIL import Image
from tqdm import tqdm
from sklearn.metrics import f1_score, precision_score, recall_score

from model import get_crop_classifier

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

class PaddyDataset(Dataset):
    def __init__(self, data_root: Path, relative_paths: list, transform=None):
        self.data_root = data_root
        self.paths = []
        self.labels = []
        self.transform = transform

        for p in relative_paths:
            full_path = data_root / p
            if full_path.exists():
                parts = Path(p).parts
                class_name = parts[-2]
                if class_name in CLASS_NAMES:
                    self.paths.append(full_path)
                    self.labels.append(CLASS_NAMES.index(class_name))

    def __len__(self):
        return len(self.paths)

    def __getitem__(self, idx):
        path = self.paths[idx]
        label = self.labels[idx]
        with Image.open(path) as img:
            img = img.convert("RGB")
        if self.transform:
            img = self.transform(img)
        return img, label

def get_transforms():
    train_transform = transforms.Compose([
        transforms.RandomResizedCrop(224, scale=(0.8, 1.0)),
        transforms.RandomHorizontalFlip(),
        transforms.RandomVerticalFlip(),
        transforms.ColorJitter(brightness=0.15, contrast=0.15, saturation=0.15),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
    ])

    val_transform = transforms.Compose([
        transforms.Resize(256),
        transforms.CenterCrop(224),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
    ])

    return train_transform, val_transform

def get_device():
    if torch.backends.mps.is_available():
        return torch.device("mps")
    elif torch.cuda.is_available():
        return torch.device("cuda")
    return torch.device("cpu")

def train_classifier(data_dir: Path, output_dir: Path, epochs: int = 10, batch_size: int = 32,
                     lr: float = 1e-3, smoke_test: bool = False):
    device = get_device()
    print(f"Using compute device: {device}")

    splits_file = data_dir / "splits.json"
    if not splits_file.exists():
        print(f"Error: splits.json not found in {data_dir}. Run generate_splits.py first.")
        sys.exit(1)

    with open(splits_file, "r") as f:
        splits_data = json.load(f)

    train_paths = splits_data["splits"]["train"]
    val_paths = splits_data["splits"]["val"]

    if smoke_test:
        print("Running in SMOKE-TEST mode (first 64 samples, 1 epoch)...")
        train_paths = train_paths[:64]
        val_paths = val_paths[:32]
        epochs = 1

    train_transform, val_transform = get_transforms()
    train_dataset = PaddyDataset(data_dir, train_paths, transform=train_transform)
    val_dataset = PaddyDataset(data_dir, val_paths, transform=val_transform)

    print(f"Loaded: {len(train_dataset)} training samples, {len(val_dataset)} validation samples.")

    train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True, num_workers=2, pin_memory=True)
    val_loader = DataLoader(val_dataset, batch_size=batch_size, shuffle=False, num_workers=2)

    model = get_crop_classifier(num_classes=len(CLASS_NAMES), pretrained=True).to(device)
    criterion = nn.CrossEntropyLoss()
    optimizer = torch.optim.AdamW(model.parameters(), lr=lr, weight_decay=1e-4)
    scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=epochs)

    output_dir.mkdir(parents=True, exist_ok=True)
    best_val_f1 = 0.0
    best_checkpoint_path = output_dir / "best_mobilenet_v3.pt"

    history = []

    for epoch in range(1, epochs + 1):
        start_time = time.time()
        model.train()
        running_loss = 0.0
        correct = 0
        total = 0

        pbar = tqdm(train_loader, desc=f"Epoch {epoch}/{epochs} [Train]")
        for images, labels in pbar:
            images, labels = images.to(device), labels.to(device)

            optimizer.zero_grad()
            outputs = model(images)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()

            running_loss += loss.item() * images.size(0)
            _, preds = outputs.max(1)
            correct += preds.eq(labels).sum().item()
            total += labels.size(0)
            pbar.set_postfix({"loss": f"{loss.item():.4f}", "acc": f"{correct/total:.3f}"})

        scheduler.step()
        train_loss = running_loss / total
        train_acc = correct / total

        # Validation
        model.eval()
        val_loss = 0.0
        val_preds, val_targets = [], []

        with torch.no_grad():
            for images, labels in val_loader:
                images, labels = images.to(device), labels.to(device)
                outputs = model(images)
                loss = criterion(outputs, labels)
                val_loss += loss.item() * images.size(0)
                _, preds = outputs.max(1)
                val_preds.extend(preds.cpu().numpy())
                val_targets.extend(labels.cpu().numpy())

        val_total = len(val_targets)
        val_loss /= val_total if val_total > 0 else 1
        val_acc = (sum(p == t for p, t in zip(val_preds, val_targets)) / val_total) if val_total > 0 else 0
        val_f1 = f1_score(val_targets, val_preds, average="macro", zero_division=0) if val_total > 0 else 0
        val_precision = precision_score(val_targets, val_preds, average="macro", zero_division=0) if val_total > 0 else 0
        val_recall = recall_score(val_targets, val_preds, average="macro", zero_division=0) if val_total > 0 else 0

        epoch_duration = time.time() - start_time
        print(f"Epoch {epoch}: Train Loss={train_loss:.4f}, Train Acc={train_acc:.3f} | "
              f"Val Loss={val_loss:.4f}, Val Acc={val_acc:.3f}, Val F1={val_f1:.3f} ({epoch_duration:.1f}s)")

        epoch_stats = {
            "epoch": epoch,
            "train_loss": train_loss,
            "train_acc": train_acc,
            "val_loss": val_loss,
            "val_acc": val_acc,
            "val_f1": val_f1,
            "val_precision": val_precision,
            "val_recall": val_recall,
            "duration_sec": epoch_duration
        }
        history.append(epoch_stats)

        # Save checkpoint if best or smoke test
        if val_f1 >= best_val_f1 or smoke_test:
            best_val_f1 = val_f1
            checkpoint = {
                "epoch": epoch,
                "model_state_dict": model.state_dict(),
                "classes": CLASS_NAMES,
                "val_f1": val_f1,
                "val_acc": val_acc,
                "architecture": "MobileNetV3-Small",
                "normalization": {
                    "mean": [0.485, 0.456, 0.406],
                    "std": [0.229, 0.224, 0.225],
                    "input_size": 224
                }
            }
            torch.save(checkpoint, best_checkpoint_path)
            print(f"Saved best checkpoint to: {best_checkpoint_path} (Val F1={val_f1:.4f})")

    with open(output_dir / "training_history.json", "w") as f:
        json.dump(history, f, indent=2)

    return best_checkpoint_path

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", type=str, default="data/paddy_doctor")
    parser.add_argument("--output-dir", type=str, default="ml/crop_classifier/checkpoints")
    parser.add_argument("--epochs", type=int, default=5)
    parser.add_argument("--batch-size", type=int, default=32)
    parser.add_argument("--lr", type=float, default=1e-3)
    parser.add_argument("--smoke-test", action="store_true")
    args = parser.parse_args()

    train_classifier(
        Path(args.data_dir),
        Path(args.output_dir),
        epochs=args.epochs,
        batch_size=args.batch_size,
        lr=args.lr,
        smoke_test=args.smoke_test
    )
