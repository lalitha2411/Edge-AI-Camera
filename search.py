import logging
import streamlit as st
from config import BASE
from database import db
from modules import storage

st.title("Search Images by Date")
day = st.date_input("Select a date", format="DD-MM-YYYY")
if st.button("Search", type="primary"):
    st.session_state.searched = day
if st.session_state.get("searched") == day:
    rows = db.search(day)
    if not rows:
        st.info("No images found for the selected date.")
    else:
        st.success(f"{len(rows)} image(s) found.")
    for row in rows:
        with st.container(border=True):
            st.subheader(f"Image {row['id']}, {day:%d-%m-%Y} at {row['capture_time']}")
            try:
                if storage.ensure_detected(row) is None:
                    st.error("The image file is missing or damaged.")
                    continue
                a, b = st.columns(2)
                a.image(str(BASE / row["image_path"]), caption="Original")
                b.image(str(BASE / row["processed_image_path"]), caption="Detections")
                dets = db.detections(row["id"])
                found = sorted({d["class_name"].title() for d in dets})
                if found:
                    st.success("Identified: " + " and ".join(found) if len(found) < 3 else "Identified: " + ", ".join(found))
                else:
                    st.warning("No person, cat or dog identified.")
                for col, name in zip(st.columns(3), ["person", "cat", "dog"]):
                    scores = [f"{d['confidence']:.1%}" for d in dets if d["class_name"] == name]
                    col.write(f"**{name.title()}:** " + (", ".join(scores) if scores else "not detected"))
            except Exception as e:
                logging.exception("Search result failed")
                st.error(f"Could not show this image: {e}")
