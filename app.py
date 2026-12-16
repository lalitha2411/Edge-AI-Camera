
import streamlit as st
import config
from database import db

# Page configuration
st.set_page_config(
    page_title="Edge AI Camera",
    page_icon="📷",
    layout="wide"
)

# Custom styling
st.markdown("""
<style>
[data-testid="stMetric"] {
    border: 1px solid #2a7f7955;
    border-left: 5px solid #2a7f79;
    border-radius: 8px;
    padding: 12px;
}
</style>
""", unsafe_allow_html=True)

# Initialize database
db.init()

# Sidebar
st.sidebar.title("EDGE AI CAMERA")
st.sidebar.caption("Real-Time Person and Pet Detection")

# Application pages
pages = [
    ("dashboard", "Dashboard"),
    ("live", "Live Camera"),
    ("image", "Image Detection"),
    ("video", "Video Detection"),
    ("search", "Search Images by Date"),
    ("history", "Detection History")
]

# Navigation
navigation_pages = [
    st.Page(
        f"views/{file}.py",
        title=title,
        default=(file == "search")
    )
    for file, title in pages
]

st.navigation(navigation_pages).run()

