"""
Inference Engine for Crop Disease Classifier
Provides:
- Image decoding and input validation
- Softmax confidence scores with uncertainty flagging
- Top-K candidate conditions
- Agronomic symptom mapping in Tamil and English
"""

import io
from pathlib import Path
from typing import Dict, Any, List, Union
import torch
import torch.nn.functional as F
from torchvision import transforms
from PIL import Image

try:
    from model import get_crop_classifier
    from label_mapping import PADDY_METADATA, PADDY_CLASSES
except ImportError:
    from .model import get_crop_classifier
    from .label_mapping import PADDY_METADATA, PADDY_CLASSES

CONFIDENCE_UNCERTAINTY_THRESHOLD = 0.50

class CropClassifierEngine:
    def __init__(self, checkpoint_path: Union[str, Path] = None, device: str = None):
        self.device = torch.device(device if device else ("mps" if torch.backends.mps.is_available() else ("cuda" if torch.cuda.is_available() else "cpu")))
        self.classes = PADDY_CLASSES
        self.model = None

        self.transform = transforms.Compose([
            transforms.Resize(256),
            transforms.CenterCrop(224),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
        ])

        if checkpoint_path and Path(checkpoint_path).exists():
            self.load_checkpoint(checkpoint_path)

    def load_checkpoint(self, checkpoint_path: Union[str, Path]):
        ckpt = torch.load(checkpoint_path, map_location=self.device, weights_only=False)
        self.classes = ckpt.get("classes", PADDY_CLASSES)
        self.model = get_crop_classifier(num_classes=len(self.classes), pretrained=False)
        self.model.load_state_dict(ckpt["model_state_dict"])
        self.model.to(self.device)
        self.model.eval()

    def predict(self, image_input: Union[bytes, str, Path, Image.Image], top_k: int = 3) -> Dict[str, Any]:
        if isinstance(image_input, (str, Path)):
            img = Image.open(image_input).convert("RGB")
        elif isinstance(image_input, bytes):
            img = Image.open(io.BytesIO(image_input)).convert("RGB")
        elif isinstance(image_input, Image.Image):
            img = image_input.convert("RGB")
        else:
            raise ValueError("Unsupported image input type")

        if self.model is None:
            return {
                "available": False,
                "status": "CLASSIFIER_MODEL_NOT_LOADED",
                "message": "Lightweight classifier checkpoint not loaded. Operating in vision-only mode.",
                "candidates": []
            }

        tensor = self.transform(img).unsqueeze(0).to(self.device)

        with torch.no_grad():
            logits = self.model(tensor)
            probs = F.softmax(logits, dim=1).squeeze(0)

        topk_probs, topk_indices = torch.topk(probs, min(top_k, len(self.classes)))

        candidates = []
        for prob, idx in zip(topk_probs.tolist(), topk_indices.tolist()):
            c_name = self.classes[idx]
            meta = PADDY_METADATA.get(c_name, {})
            candidates.append({
                "condition": c_name,
                "confidence": round(prob, 4),
                "scientific_name": meta.get("scientific_name", "N/A"),
                "tamil_name": meta.get("tamil_name", c_name),
                "category": meta.get("category", "unknown"),
                "symptoms_en": meta.get("symptoms_en", ""),
                "symptoms_ta": meta.get("symptoms_ta", ""),
                "tnau_guideline_en": meta.get("tnau_guideline", ""),
                "tnau_guideline_ta": meta.get("tnau_guideline_ta", "")
            })

        top1 = candidates[0]
        is_uncertain = top1["confidence"] < CONFIDENCE_UNCERTAINTY_THRESHOLD

        return {
            "available": True,
            "status": "UNCERTAIN" if is_uncertain else "CANDIDATES_IDENTIFIED",
            "is_uncertain": is_uncertain,
            "top1_confidence": top1["confidence"],
            "top1_condition": top1["condition"],
            "candidates": candidates,
            "device": str(self.device)
        }
