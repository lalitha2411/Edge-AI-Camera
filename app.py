
import streamlit as st
import config
from database import db

st.set_page_config(
    page_title="Edge AI Camera",
    page_icon="📷",
    layout="wide"
)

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

st.sidebar.title("EDGE AI CAMERA")
st.sidebar.caption("Person and Pet Detection")

# Page navigation
pages = [
    ("dashboard.py", "Dashboard"),
    ("live.py", "Live Camera"),
    ("image.py", "Image Detection"),
    ("video.py", "Video Detection"),
    ("search.py", "Search Images by Date"),
    ("history.py", "Detection History")
]

navigation_pages = [
    st.Page(
        file,
        title=title,
        default=(file == "search.py")
    )
    for file, title in pages
]

st.navigation(navigation_pages).run()
