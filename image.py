import logging
from datetime import datetime
import streamlit as st
from config import CONF
from modules import storage
from modules.detection import detect, describe

st.title("Image Detection")
conf = st.slider("Confidence threshold", 0.1, 0.9, CONF)
file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])
if file:
    try:
        frame, taken = storage.read_upload(file.getvalue())
        dets, annotated, ms = detect(frame, conf)
        a, b = st.columns(2)
        a.image(frame, channels="BGR", caption="Original")
        b.image(annotated, channels="BGR", caption=f"Processed in {ms:.0f} ms")
        (st.success if dets else st.warning)(describe(dets))
        if taken:
            st.write(f"Capture time from the photo: {taken}")
        else:
            st.write("This file has no capture date. Enter it if you know it.")
            day = st.date_input("Capture date", value=None, format="DD-MM-YYYY")
            clock = st.time_input("Capture time", value=None)
            if day and clock:
                taken = datetime.combine(day, clock)
            st.caption("Without both, the image is saved but will not appear in date search.")
        if st.button("Save to database"):
            storage.save(frame, annotated, dets, "upload", taken, "uploaded_images")
            st.success("Saved.")
    except Exception as e:
        logging.exception("Image upload failed")
        st.error(f"Could not process this image: {e}")
