from pathlib import Path
import zipfile
import json
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Visor Geográfico Institucional | Bolivia", layout="wide", initial_sidebar_state="collapsed")
st.markdown("<style>header[data-testid='stHeader']{display:none}.block-container{padding:0!important;max-width:none!important}iframe{border:0!important}</style>", unsafe_allow_html=True)
root = Path(__file__).resolve().parent
@st.cache_data
def build():
    with zipfile.ZipFile(root / "coberturas.zip") as z:
        raw = {key:json.loads(z.read(name)) for key,name in {
            "dep":"departamentos.geojson","base":"base_p_22_12_26.geojson",
            "epsas":"epsas.geojson","estado":"estado_40_para_analizar.geojson","estado3":"estado_3.geojson"}.items()}
    data=json.dumps(raw,ensure_ascii=False,separators=(",",":"),allow_nan=False).replace("<","\\u003c")
    return (root/"visor.html").read_text(encoding="utf-8").replace("/* DATA */null",data)
components.html(build(), height=940, scrolling=True)
