import streamlit as st
import pandas as pd
import qrcode
from PIL import Image
import io, os

st.markdown("""
<style>
.stApp { background-color:#8C1D40 !important; color:white !important; }
div, span, p, label, h1, h2, h3 { color:white !important; }
.metric-card { background:white !important; color:black !important;
               padding:16px; border-radius:12px; box-shadow:0 2px 12px rgba(0,0,0,.3); }
table { background:white !important; color:black !important; }
.stSelectbox div { background:white !important; color:black !important; }
.stButton>button { background-color:#FFD100 !important; color:black !important; border-radius:8px; }
</style>
""", unsafe_allow_html=True)

st.title("✈️ Virgin Atlantic — Cabin Materials Explorer")

BASE = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE, "cabin_materials.csv"))
row = df.iloc[0]

c1 = st.columns(1)[0]
with c1:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.metric("Weight (kg)", int(row["weight_kg"]))
    st.markdown('</div>', unsafe_allow_html=True)

st.subheader("Material Details")
detail_df = pd.DataFrame({
    "Property":["Cabin Material","Composition","Certifications","Repair History","End‑of‑Life"],
    "Value":[row["cabin_material"],row["composition"],row["certifications"],row["repair_history"],row["end_of_life"]]
})
st.dataframe(detail_df, hide_index=True, use_container_width=True)

st.subheader("Assembly Components")
st.write(row["component_list"])

st.subheader("Digital Passport QR")
qr = qrcode.QRCode(box_size=8, border=3)
qr.add_data(row["qr_url"])
qr.make(fit=True)
img = qr.make_image(fill_color="black", back_color="white")
buf = io.BytesIO()
img.save(buf, format="PNG")
buf.seek(0)
st.image(buf, width=180)
st.code(row["qr_url"])
