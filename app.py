"""油電車大電池健檢｜網站入口。執行：streamlit run app.py"""
import streamlit as st

st.set_page_config(page_title="油電車大電池健檢", page_icon="🔋", layout="centered",
                   initial_sidebar_state="collapsed")

import ui  # noqa: E402

ui.setup()

pages = [
    st.Page("views/home.py", title="油電車大電池健檢", default=True),
    st.Page("views/guide.py", title="新手教學", url_path="guide"),
    st.Page("views/standard.py", title="我們怎麼判斷", url_path="standard"),
    st.Page("views/lookup.py", title="查同款車", url_path="lookup"),
    st.Page("views/checks.py", title="我們檢查什麼", url_path="checks"),
    st.Page("views/report_h13.py", title="健檢報告 H13", url_path="report-h13"),
    st.Page("views/contact.py", title="聯絡我們", url_path="contact"),
]
st.navigation(pages, position="hidden").run()
