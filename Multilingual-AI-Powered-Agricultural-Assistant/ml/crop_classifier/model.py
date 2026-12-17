"""
MobileNetV3-Small Architecture for Edge Agricultural Image Diagnosis
Lightweight (~1.5M parameters) optimized for high throughput, mobile devices, and low-latency inference.
"""

import torch
import torch.nn as nn
from torchvision import models

def get_crop_classifier(num_classes: int = 10, pretrained: bool = True):
    """
    Builds a MobileNetV3-Small model adapted for agricultural leaf disease classification.
    """
    if pretrained:
        try:
            weights = models.MobileNet_V3_Small_Weights.DEFAULT
            model = models.mobilenet_v3_small(weights=weights)
        except Exception as e:
            print(f"Warning: Could not download pretrained weights ({e}). Initializing random weights.")
            model = models.mobilenet_v3_small(weights=None)
    else:
        model = models.mobilenet_v3_small(weights=None)

    # Replace final classifier layer
    in_features = model.classifier[3].in_features
    model.classifier[3] = nn.Sequential(
        nn.Linear(in_features, 256),
        nn.Hardswish(),
        nn.Dropout(p=0.2),
        nn.Linear(256, num_classes)
    )
    return model
