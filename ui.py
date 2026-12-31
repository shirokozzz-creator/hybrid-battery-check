"""共用：樣式、設定、把 HTML 片段放進頁面。"""
import base64
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).parent

# ── 設定 ──────────────────────────────────────────────
# LINE 官方帳號還沒開：LINE_URL 留空白，所有聯絡按鈕會連到「留言給我們」頁（裡面是 Google 表單）。
# 之後開好 LINE：LINE_URL 填 https://lin.ee/xxxxxxx，CONTACT_NAME 改成 "LINE "（後面留一個空格）。
LINE_URL = ""
CONTACT_NAME = "留言"
FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLScMO713TKzF-dK6UFoa9Xgi0zomvIUr4lfa6b4hnCEaNwns_Q/viewform"

# 文字版網頁（不會休眠）
DOCS_URL = "https://shirokozzz-creator.github.io/hybrid-battery-check/"

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;500;700;900&display=swap');
html, body, [class*="css"], .stMarkdown, .stMarkdown p, button, input, select {
  font-family: 'Noto Sans TC', sans-serif !important;
}
.stApp { background: #F3F5F4; }
#MainMenu, footer, header[data-testid="stHeader"], [data-testid="stToolbar"],
[data-testid="stDecoration"], [data-testid="stStatusWidget"] { display: none !important; }
.block-container { max-width: 480px !important; padding: 0 0 2rem 0 !important; }
[data-testid="stVerticalBlock"] { gap: 0 !important; }
[data-testid="stHeaderActionElements"], .stMarkdown a.anchor-link { display: none !important; }
.stMarkdown h1, .stMarkdown h2, .stMarkdown h3 { padding: 0 !important; font-family: inherit !important; letter-spacing: 0; }
.stMarkdown h1 span, .stMarkdown h2 span { display: inline; }
.stMarkdown p { margin: 0; }
.stMarkdown { font-size: inherit; }
[data-testid="stElementContainer"] { margin: 0 !important; }
.pad { padding: 0 18px; }
details summary { list-style: none; cursor: pointer; }
details summary::-webkit-details-marker { display: none; }
details .chev { display: inline-block; transition: transform .15s; }
details[open] .chev { transform: rotate(90deg); }
div[data-testid="stSelectbox"], div[data-testid="stNumberInput"] { padding: 0 18px; margin-top: 10px; }
</style>
"""


def setup():
    st.markdown(CSS, unsafe_allow_html=True)


def line_url():
    return LINE_URL or "contact"


def show_html(s: str):
    """放一段 HTML。先去掉縮排和空行，避免被當成 Markdown。"""
    lines = [ln.strip() for ln in s.splitlines()]
    st.markdown("\n".join(ln for ln in lines if ln), unsafe_allow_html=True)


def snippet(name: str) -> str:
    s = (ROOT / "views" / "html" / name).read_text(encoding="utf-8")
    url = line_url()
    s = s.replace("@@LINE@@", url).replace("@@NAME@@", CONTACT_NAME)
    if not LINE_URL:
        s = s.replace('href="contact" target="_blank"', 'href="contact" target="_self"')
    return s


def data_uri(path: Path) -> str:
    mime = "image/png" if path.suffix.lower() == ".png" else "image/jpeg"
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()
