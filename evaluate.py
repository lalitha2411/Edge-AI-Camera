"""Precision, recall and mAP on your own annotated data: python evaluate.py data.yaml
Labels must use COCO class IDs (0, 15, 16)."""
import sys
from ultralytics import YOLO
from config import MODEL_PATH

m = YOLO(str(MODEL_PATH)).val(data=sys.argv[1], classes=[0, 15, 16])
print("precision", m.box.mp, "recall", m.box.mr, "mAP50", m.box.map50, "mAP50-95", m.box.map)
