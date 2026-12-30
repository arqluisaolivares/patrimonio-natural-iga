"""Muestra la página cifrada index.html. El contenido solo se abre en el navegador con la contraseña."""
from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Acceso con contraseña", page_icon="🔒", layout="wide")
st.markdown("""<style>
header[data-testid="stHeader"], footer, [data-testid="stToolbar"] {display: none}
[data-testid="stMainBlockContainer"], .block-container {padding: 0 !important; max-width: 100% !important}
[data-testid="stVerticalBlock"] {gap: 0 !important}
iframe {display: block; border: 0; width: 100% !important; height: 100dvh !important}
[data-testid="stAppViewContainer"], [data-testid="stMain"] {overflow: hidden}
</style>""", unsafe_allow_html=True)
st.iframe((Path(__file__).parent / "index.html").read_text(encoding="utf-8"), height=900, alt="Acceso con contraseña")
