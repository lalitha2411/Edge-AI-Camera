import pandas as pd
import streamlit as st
from config import BASE
from database import db
from modules import storage
from modules.detection import describe

st.title("Detection History")
day = st.date_input("Date (leave empty for all)", value=None, format="DD-MM-YYYY")
kind = st.selectbox("Object", ["all", "person", "cat", "dog"])
rows = db.search(day, None if kind == "all" else kind)
if not rows:
    st.info("No records match these filters.")
else:
    for r in rows:
        r["confidence"] = describe(db.detections(r["id"]))
    st.dataframe(pd.DataFrame(rows)[["id", "filename", "capture_date", "capture_time",
                 "source_type", "detected_objects", "confidence"]], hide_index=True)
    chosen = st.selectbox("View record", [r["id"] for r in rows])
    row = next(r for r in rows if r["id"] == chosen)
    path = BASE / (row["processed_image_path"] or row["image_path"])
    if path.is_file():
        st.image(str(path), caption=row["confidence"])
    else:
        st.error("The image file is missing.")
    if st.checkbox(f"Confirm deleting record {chosen}") and st.button("Delete record"):
        storage.delete(row)
        st.rerun()
