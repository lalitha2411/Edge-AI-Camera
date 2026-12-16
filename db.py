import sqlite3
from contextlib import contextmanager
from config import BASE, DB_PATH

@contextmanager
def connect(path=None):
    con = sqlite3.connect(path or DB_PATH, timeout=15)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys=ON")
    try:
        with con:
            yield con
    finally:
        con.close()

def init():
    with connect() as con:
        con.executescript((BASE / "database" / "schema.sql").read_text())

def query(sql, args=()):
    with connect() as con:
        return [dict(r) for r in con.execute(sql, args)]

def execute(sql, args=()):
    with connect() as con:
        return con.execute(sql, args).lastrowid

def set_detections(image_id, dets):
    names = ",".join(sorted({d["class_name"] for d in dets}))
    with connect() as con:
        con.execute("DELETE FROM detections WHERE image_id=?", (image_id,))
        con.executemany(
            "INSERT INTO detections(image_id,class_name,confidence,x1,y1,x2,y2) "
            "VALUES(?,:class_name,:confidence,:x1,:y1,:x2,:y2)".replace("?", str(int(image_id))), dets)
        con.execute("UPDATE images SET detected_objects=?, detection_count=?, processed=1 WHERE id=?",
                    (names, len(dets), image_id))

def detections(image_id):
    return query("SELECT * FROM detections WHERE image_id=?", (image_id,))

def search(date=None, class_name=None):
    sql, args = "SELECT * FROM images WHERE 1=1", []
    if date:
        sql += " AND capture_date=?"
        args.append(str(date))
    if class_name:
        sql += " AND id IN (SELECT image_id FROM detections WHERE class_name=?)"
        args.append(class_name)
    return query(sql + " ORDER BY captured_at DESC", args)
