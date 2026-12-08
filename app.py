from pathlib import Path

import streamlit as st

st.set_page_config(page_title="예산 적정성 검토", layout="wide")
st.iframe(
    Path(__file__).with_name("예산검토.html"),
    height="content",
    alt="예산 자료 업로드와 지출 요청 검토 화면",
)
