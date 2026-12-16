import logging
from pathlib import Path

BASE = Path(__file__).resolve().parent
MODEL_PATH = BASE / "models" / "yolov9t.pt"
DB_PATH = BASE / "database" / "edge_ai_camera.db"
CLASSES = {0: "person", 15: "cat", 16: "dog"}
CONF, IMG_SIZE = 0.40, 640

(BASE / "logs").mkdir(exist_ok=True)
logging.basicConfig(filename=BASE / "logs" / "app.log", level=logging.INFO,
                    format="%(asctime)s %(levelname)s %(name)s: %(message)s")
