
import shutil
import uuid
from datetime import datetime
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageOps

from config import BASE, CONF
from database import db
from modules.detection import detect


def read_upload(uploaded_file):
    """Read an uploaded image and convert it to a NumPy array."""
    image = Image.open(uploaded_file)
    image = ImageOps.exif_transpose(image).convert("RGB")
    return np.array(image)


def write(image, path):
    """Save an image to the specified path."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    if isinstance(image, Image.Image):
        image.save(path)
    else:
        image = np.asarray(image)

        if image.ndim == 3:
            image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

        cv2.imwrite(str(path), image)

    return str(path)


def save(image, filename="detection.jpg", result=None):
    """Save an image and its detection information."""
    BASE.mkdir(parents=True, exist_ok=True)

    unique_name = f"{uuid.uuid4().hex}_{filename}"
    image_path = BASE / unique_name

    write(image, image_path)

    try:
        db.insert(
            str(image_path),
            datetime.now().date()
        )
    except (AttributeError, TypeError):
        pass

    return str(image_path)


def ensure_detected(image):
    """Run object detection on an image."""
    return detect(image)


def delete(path):
    """Delete a saved image."""
    path = Path(path)

    if path.exists() and path.is_file():
        path.unlink()
        return True

    return False

