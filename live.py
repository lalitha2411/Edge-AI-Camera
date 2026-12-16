import logging, os, time
from datetime import datetime
import psutil
import streamlit as st
from config import CONF
from modules import storage
from modules.camera import Camera
from modules.detection import detect, describe

st.title("Live Camera")
kind = st.radio("Camera", ["Webcam (Windows testing)", "Raspberry Pi camera"],
                index=0 if os.name == "nt" else 1)
conf = st.slider("Confidence threshold", 0.1, 0.9, CONF)
gap = st.number_input("Seconds between automatic saves", 1, 300, 5)
only = st.checkbox("Save only when a person, cat or dog is detected", value=True)
a, b = st.columns(2)
if a.button("Start camera", type="primary"):
    st.session_state.running = True
if b.button("Stop camera"):
    st.session_state.running = False

if st.session_state.get("running"):
    camera, last = None, 0
    view, info = st.empty(), st.empty()
    try:
        camera = Camera(kind)
        process = psutil.Process()
        while True:
            start = time.perf_counter()
            frame = camera.read()
            dets, annotated, ms = detect(frame, conf)
            view.image(annotated, channels="BGR")
            if time.time() - last >= gap and (dets or not only):
                storage.save(frame, annotated, dets, "camera", datetime.now())
                last = time.time()
            info.write(f"{describe(dets)}  \nFPS {1 / (time.perf_counter() - start):.1f}, "
                       f"inference {ms:.0f} ms, CPU {psutil.cpu_percent():.0f}%, "
                       f"app RAM {process.memory_info().rss / 1e6:.0f} MB")
    except Exception as e:
        logging.exception("Camera failed")
        st.session_state.running = False
        st.error(f"Camera stopped: {e}")
    finally:
        if camera:
            camera.close()
