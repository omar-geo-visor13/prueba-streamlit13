from pathlib import Path
import zipfile
import json
import streamlit as st
import streamlit.components.v1 as components

root = Path(__file__).resolve().parent

@st.cache_data
def build(version):
    with zipfile.ZipFile(root / "coberturas.zip") as z:
        config = json.loads(z.read("config.json"))
        raw = {l["key"]: json.loads(z.read(l["file"])) for l in config["layers"]}
    def safe(value):
        return json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False).replace("<", "\\u003c")
    html = (root / "visor.html").read_text(encoding="utf-8")
    # Replace in a single pass, never search within user data.
    import re
    values = {"DATA": safe(raw), "CONFIG": safe(config)}
    return config["title"], re.sub(r"/\* (DATA|CONFIG) \*/null", lambda m: values[m[1]], html)

title, html = build(((root / "coberturas.zip").stat().st_mtime_ns, (root / "visor.html").stat().st_mtime_ns))
st.set_page_config(page_title=title, layout="wide", initial_sidebar_state="collapsed")
st.markdown("<style>header[data-testid='stHeader']{display:none}.block-container{padding:0!important;max-width:none!important}iframe{border:0!important}</style>", unsafe_allow_html=True)
components.html(html, height=940, scrolling=True)
