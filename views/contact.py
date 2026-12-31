import streamlit as st

import ui

ui.show_html(f"""
<div style="max-width: 480px; margin: 0 auto; font-family: 'Noto Sans TC', sans-serif; color: #10201C">
  <div style="display: flex; align-items: center; gap: 10px; padding: 14px 16px; background: #10201C; color: #FFFFFF">
    <a href="./" target="_self" style="color: #FFFFFF; text-decoration: none; font-size: 28px; line-height: 1; padding: 6px 20px 8px 8px; margin: -6px 0 -8px -8px">‹</a>
    <span style="font-weight: 700; font-size: 16px">留言給我們</span>
  </div>
  <div style="padding: 24px 18px 16px; display: flex; flex-direction: column; gap: 10px">
    <span style="align-self: flex-start; background: #FFF3D6; color: #7A4B00; border-radius: 999px; padding: 5px 12px; font-size: 13px; font-weight: 700">LINE 官方帳號建置中</span>
    <h1 style="margin: 0; font-size: 24px; font-weight: 900">先在這裡留言</h1>
    <p style="margin: 0; font-size: 15px; line-height: 1.7; color: #3B4A46">寫下車款、年份、里程和想問的事。留言不會公開，記得留 Email 或 LINE ID，我們才回得了你。</p>
    <p style="margin: 0; font-size: 13px; line-height: 1.6; color: #5A6B66">下面的表單沒出現？<a href="{ui.FORM_URL}" target="_blank" style="color: #0B6B4F">點這裡直接打開</a></p>
  </div>
</div>
""")

st.components.v1.iframe(ui.FORM_URL + "?embedded=true", height=900, scrolling=True)
