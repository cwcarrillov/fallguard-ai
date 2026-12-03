from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="FallGuard AI Pro 3.0", page_icon="✚", layout="wide", initial_sidebar_state="collapsed")
st.markdown("""<style>
.stApp {background:#0a111b;}
[data-testid="stHeader"] {background:transparent;}
[data-testid="stMainBlockContainer"] {padding:0.5rem 0 1rem;max-width:100%;}
[data-testid="stSidebar"] {display:none;}
iframe {display:block;width:100%;border:0;}
</style>""", unsafe_allow_html=True)
fallguard = components.declare_component("fallguard", path=str(Path(__file__).resolve().parent / "frontend"))
fallguard(key="fallguard_monitor", default=None)
