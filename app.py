import streamlit as st
import config  # sets up logging
from database import db

st.set_page_config(page_title="Edge AI Camera", page_icon="📷", layout="wide")
st.markdown("""<style>
[data-testid="stMetric"]{border:1px solid #2a7f7955;border-left:5px solid #2a7f79;border-radius:8px;padding:12px}
</style>""", unsafe_allow_html=True)
db.init()
st.sidebar.title("EDGE AI CAMERA")
pages = [("dashboard", "Dashboard"), ("live", "Live Camera"), ("image", "Image Detection"),
         ("video", "Video Detection"), ("search", "Search Images by Date"), ("history", "Detection History")]
st.navigation([st.Page(f"views/{f}.py", title=t, default=(f == "search")) for f, t in pages]).run()
