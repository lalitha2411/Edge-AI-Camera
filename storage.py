import shutil, uuid
from datetime import datetime
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageOps
from config import BASE, CONF
from database import db
from modules.detection import detect

def read_upload(data):
    """Return (BGR image, EXIF capture datetime or None)."""
    import io
    img = Image.open(io.BytesIO(data))
    exif = img.getexif()
    raw = exif.get_ifd(0x8769).get(36867)  # DateTimeOriginal only
    try:
        taken = datetime.strptime(raw, "%Y:%m:%d %H:%M:%S") if raw else None
    except ValueError:
        taken = None
    rgb = np.array(ImageOps.exif_transpose(img).convert("RGB"))
    return cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR), taken

def write(folder, name, frame):
    path = BASE / folder / name
    path.parent.mkdir(parents=True, exist_ok=True)
    if not cv2.imwrite(str(path), frame):
        raise OSError("Could not save the image")
    return path.relative_to(BASE).as_posix()

def save(frame, annotated, dets, source, when, folder="captured_images", video_id=None):
    """when=None means the capture date is unknown, so date search will skip it."""
    if shutil.disk_usage(BASE).free < 200 * 1024 * 1024:
        raise OSError("Less than 200 MB of disk space is left")
    day = when.strftime("%Y-%m-%d") if when else "unknown_date"
    stamp = (when or datetime.now()).strftime("%H%M%S")
    name = f"{stamp}_{uuid.uuid4().hex[:10]}.jpg"
    original = write(f"{folder}/{day}", name, frame)
    processed = write(f"processed_images/{day}", name, annotated)
    image_id = db.execute(
        "INSERT INTO images(filename,image_path,processed_image_path,captured_at,capture_date,"
        "capture_time,source_type,video_id) VALUES(?,?,?,?,?,?,?,?)",
        (name, original, processed, when.isoformat(" ", "seconds") if when else None,
         day if when else None, when.strftime("%H:%M:%S") if when else None, source, video_id))
    db.set_detections(image_id, dets)
    return image_id

def ensure_detected(row, conf=CONF):
    """Run YOLO only if this record has no stored result or no processed image."""
    original = BASE / row["image_path"]
    if not original.is_file():
        return None
    processed = BASE / (row["processed_image_path"] or "missing")
    if not row["processed"] or not processed.is_file():
        frame = cv2.imread(str(original))
        if frame is None:
            return None
        dets, annotated, _ = detect(frame, conf)
        row["processed_image_path"] = write("processed_images/redone", row["filename"], annotated)
        db.execute("UPDATE images SET processed_image_path=? WHERE id=?",
                   (row["processed_image_path"], row["id"]))
        db.set_detections(row["id"], dets)
    return row

def delete(row):
    for key in ("image_path", "processed_image_path"):
        path = (BASE / (row[key] or "")).resolve()
        if path.is_file() and BASE in path.parents:
            path.unlink()
    db.execute("DELETE FROM images WHERE id=?", (row["id"],))
