import pandas as pd
import streamlit as st
from config import BASE
from database import db

st.title("Dashboard")
one = lambda sql: db.query(sql)[0]["n"]
count = lambda c: one(f"SELECT COUNT(*) n FROM detections WHERE class_name='{c}'")
stats = {"Images captured (camera)": one("SELECT COUNT(*) n FROM images WHERE source_type='camera'"),
         "Images processed": one("SELECT COUNT(*) n FROM images WHERE processed=1"),
         "Videos processed": one("SELECT COUNT(*) n FROM videos WHERE processing_status='completed'"),
         "Person detections": count("person"), "Cat detections": count("cat"), "Dog detections": count("dog")}
cols = st.columns(3)
for i, (label, value) in enumerate(stats.items()):
    cols[i % 3].metric(label, value)

daily = db.query("SELECT capture_date date, COUNT(*) images FROM images WHERE capture_date IS NOT NULL GROUP BY 1 ORDER BY 1")
if daily:
    st.subheader("Images per day")
    st.bar_chart(pd.DataFrame(daily).set_index("date"))

recent = db.search()[:8]
if recent:
    st.subheader("Latest images")
    for i, r in enumerate(recent[:4]):
        path = BASE / (r["processed_image_path"] or r["image_path"])
        if i == 0:
            grid = st.columns(4)
        if path.is_file():
            grid[i].image(str(path), caption=r["captured_at"] or "Date unknown")
    st.subheader("Recent detection history")
    st.dataframe(pd.DataFrame(recent)[["id", "captured_at", "source_type", "detected_objects", "detection_count"]], hide_index=True)
else:
    st.info("Nothing stored yet. Upload an image or start the camera.")
