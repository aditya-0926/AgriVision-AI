import streamlit as st

from ui_pages.home import show_home
from ui_pages.disease_detection import show_detection
from ui_pages.analytics import show_analytics
from ui_pages.about import show_about


st.set_page_config(
    page_title="AgriVision AI",
    page_icon="🌱",
    layout="wide"
)


def load_css():
    with open("assets/style.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )


load_css()
st.sidebar.image(
    "assets/logo.png",
    width=200
)
st.sidebar.markdown("""
# 🌱 AgriVision AI
### Smart Agriculture Platform

AI-powered crop monitoring and farmer decision support.

---
""")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Dashboard",
        "🔍 Disease Detection",
        "📊 Analytics",
        "ℹ️ About"
    ]
)

if page == "🏠 Dashboard":
    show_home()

elif page == "🔍 Disease Detection":
    show_detection()

elif page == "📊 Analytics":
    show_analytics()

elif page == "ℹ️ About":
    show_about()