import logging, uuid
from datetime import datetime
from pathlib import Path
import pandas as pd
import streamlit as st
from config import BASE, CONF
from modules import video_processing

st.title("Video Detection")
conf = st.slider("Confidence threshold", 0.1, 0.9, CONF)
every = st.number_input("Detect on every Nth frame", 1, 60, 5)
gap = st.number_input("Seconds between saved frames", 1, 60, 3)
file = st.file_uploader("Upload a video", type=["mp4", "avi", "mov"])
started = None
if st.checkbox("I know when this video was recorded"):
    day = st.date_input("Recording date", format="DD-MM-YYYY")
    clock = st.time_input("Recording start time")
    started = datetime.combine(day, clock)
if file and st.button("Process video"):
    try:
        path = BASE / "uploaded_videos" / f"{uuid.uuid4().hex}{Path(file.name).suffix.lower()}"
        path.parent.mkdir(exist_ok=True)
        path.write_bytes(file.getbuffer())
        bar = st.progress(0.0)
        rows, output = video_processing.process(path, Path(file.name).name, conf, every, gap, started, bar.progress)
        if rows:
            table = pd.DataFrame(rows)
            st.subheader("Summary")
            st.dataframe(table.groupby("object").confidence.agg(["count", "max", "mean"]))
            st.dataframe(table, hide_index=True)
        else:
            st.warning("No person, cat or dog detected.")
        st.download_button("Download processed video", output.read_bytes(), "processed.mp4", "video/mp4")
    except Exception as e:
        logging.exception("Video processing failed")
        st.error(f"Could not process this video: {e}")
