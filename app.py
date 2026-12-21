import sqlite3
import uuid
from pathlib import Path

import pandas as pd
import streamlit as st
from PIL import Image, ImageOps

from database import save, find  # also loads YOLO and OCR
from pipeline import read_label

st.set_page_config(page_title="Industrial Label Reader", page_icon="🏷️", layout="wide")

# A header styled like a metal equipment plate
st.markdown("""
<style>
.plate {background: linear-gradient(160deg,#dfe3e6,#aab2b9); color:#17212b;
        border:2px solid #6b747c; border-radius:6px; padding:18px 28px;
        box-shadow: inset 0 0 0 4px #c9cfd4; margin-bottom:18px;}
.plate h1 {color:#17212b; margin:0; padding:0; font-size:2rem;}
.plate p {margin:4px 0 0 0;}
</style>
<div class="plate">
  <h1>Industrial Label Reader</h1>
  <p>Photograph a label, check the text, and save it to your records.</p>
</div>
""", unsafe_allow_html=True)


def load_records():
    if not Path("labels.db").exists():
        return pd.DataFrame()
    con = sqlite3.connect("labels.db")
    df = pd.read_sql("SELECT * FROM records ORDER BY id DESC", con)
    con.close()
    return df


def delete_record(record_id):
    con = sqlite3.connect("labels.db")
    with con:
        con.execute("DELETE FROM records WHERE id = ?", (record_id,))
    con.close()


scan_tab, records_tab = st.tabs(["Scan a label", "Saved records"])

with scan_tab:
    file = st.file_uploader("Upload a label photo", type=["jpg", "jpeg", "png"])

    if not file:
        st.info("Upload a clear photo with the whole label visible.")
    else:
        if st.session_state.get("file_id") != file.file_id:
            Path("uploads").mkdir(exist_ok=True)
            path = f"uploads/{uuid.uuid4().hex}.jpg"
            ImageOps.exif_transpose(Image.open(file)).convert("RGB").save(path)
            with st.spinner("Finding and reading the label..."):
                st.session_state.plates = read_label(path)
            st.session_state.path = path
            st.session_state.file_id = file.file_id

        photo, result = st.columns(2, gap="large")
        photo.image(st.session_state.path)

        with result:
            if not st.session_state.plates:
                st.warning("No label found. Move closer, reduce glare and upload again.")

            for i, plate in enumerate(st.session_state.plates):
                st.subheader(f"Label {i + 1}")
                st.progress(plate["confidence"],
                            text=f"Detection confidence: {plate['confidence']:.0%}")
                text = st.text_area("Check and correct the text",
                                    "\n".join(plate["lines"]), height=280,
                                    key=f"{file.file_id}_{i}")

                serial = find(r"(?:S/N|S\.\s*No\.?|Serial\s*No\.?)\s*:?\s*([A-Z0-9-]+)", text)
                equipment = find(r"Equipment\s*ID\s*:?\s*([A-Z0-9-]+)", text)
                left, right = st.columns(2)
                left.metric("Serial number", serial or "Not found")
                right.metric("Equipment ID", equipment or "Not found")

                if st.button("Save record", type="primary", key=f"save_{file.file_id}_{i}"):
                    save(st.session_state.path, text, plate["confidence"])
                    st.toast("Record saved")

with records_tab:
    df = load_records()
    if df.empty:
        st.info("No records yet. Scan a label and save it.")
    else:
        a, b, c = st.columns(3)
        a.metric("Records", len(df))
        b.metric("With serial number", int(df["serial_no"].notna().sum()))
        c.metric("Average detection confidence", f"{df['confidence'].mean():.0%}")

        query = st.text_input("Search by serial number, equipment ID or any text")
        shown = df
        if query:
            match = df.astype(str).apply(
                lambda col: col.str.contains(query, case=False, regex=False))
            shown = df[match.any(axis=1)]

        st.dataframe(shown, hide_index=True)
        st.download_button("Download as CSV", shown.to_csv(index=False),
                           "label_records.csv", "text/csv")

        with st.expander("Delete a record"):
            record_id = st.selectbox("Record ID", df["id"])
            sure = st.checkbox("I want to permanently delete this record")
            if st.button("Delete record", disabled=not sure):
                delete_record(int(record_id))
                st.rerun()
