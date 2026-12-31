from datetime import date

import pandas as pd
import streamlit as st

import ui

df = pd.read_csv(ui.ROOT / "data" / "cars_public.csv", dtype={"編號": str, "出廠年": str})
df["備註"] = df["備註"].fillna("")
df["平台"] = df["平台"].fillna("")

LEVEL = {
    "健康": ("#1F8A4C", "#E6F4EC", "#155E36"),
    "有衰退跡象": ("#D99A14", "#FFF4DA", "#7A5300"),
    "明顯衰退": ("#C2410C", "#FDEDE6", "#9A3412"),
    "待複量": ("#8FA39C", "#E4EAE8", "#3B4A46"),
    "鋰電另判": ("#8FA39C", "#E4EAE8", "#3B4A46"),
}
OTHER = "其他車款（還沒量過）"
BAT = {"原廠": "原廠電池", "換過": "電池換過", "未確認": "電池有沒有換過未確認"}

ui.show_html("""
<div style="max-width: 480px; margin: 0 auto; color: #10201C; font-family: 'Noto Sans TC', sans-serif">
  <div style="display: flex; align-items: center; gap: 10px; padding: 14px 16px; background: #10201C; color: #FFFFFF">
    <a href="./" target="_self" style="color: #FFFFFF; text-decoration: none; font-size: 28px; line-height: 1; padding: 6px 20px 8px 8px; margin: -6px 0 -8px -8px">‹</a>
    <span style="font-weight: 700; font-size: 16px">查同款車</span>
  </div>
  <div style="padding: 22px 18px 6px">
    <h1 style="margin: 0; font-size: 24px; line-height: 1.35; font-weight: 900">這款車的大電池，<br>我們量過的結果</h1>
  </div>
</div>
""")

counts = df["車款"].value_counts()
models = list(counts.index) + [OTHER]
# 首頁按鈕會帶 ?m=rav4 這種代號進來，直接選好車款
KEYS = {"rav4": "RAV4 油電（5 代）", "prius4": "Prius 4", "es300h": "Lexus ES300h（7 代）",
        "ct200h": "Lexus CT200h", "cc": "Corolla Cross 油電"}
want = KEYS.get(st.query_params.get("m", ""), "RAV4 油電（5 代）")
default = models.index(want) if want in models else 0
_rows = df[df["車款"] == models[default]]
def_year = int(_rows["出廠年"].astype(int).median()) if len(_rows) else 2019
model = st.selectbox("車款", models, index=default)
this_year = date.today().year
year = st.selectbox("出廠年", list(range(this_year, 2005, -1)), index=this_year - def_year)
km = st.number_input("里程（萬公里）", min_value=0, max_value=60, value=15, step=1)


def warranty(y, k):
    """台灣原廠大電池保固：2019 年式起 8 年或 16 萬公里；更早 5 年或 12 萬公里，先到為準。"""
    years, limit = (8, 16) if y >= 2019 else (5, 12)
    end = y + years
    rule = f"{years} 年或 {limit} 萬公里，先到為準"
    red, yellow, green = ("#FDEDE6", "#9A3412"), ("#FFF4DA", "#7A5300"), ("#E6F4EC", "#155E36")
    if k > limit or end < this_year:
        return red, "原廠大電池保固應該已經過了", f"這個年份是 {rule}。過保後大電池有問題要自己付錢，建議量一次，知道現在的狀況。"
    if k == limit or end == this_year:
        return yellow, "保固可能剛到期，先查清楚", f"這個年份是 {rule}。請用實際交車日和里程向原廠確認。"
    if end == this_year + 1 or k >= limit - 2:
        why = f"{end} 年到期" if end == this_year + 1 else f"離 {limit} 萬公里不遠了"
        return yellow, f"保固快到了：{why}", f"這個年份是 {rule}。建議到期前量一次，有狀況可以早點回原廠檢查。"
    return green, "應該還在原廠保固內", f"這個年份是 {rule}，大約到 {end} 年。亮燈或有異常，先回原廠處理。"


def pill(level):
    c, bg, fg = LEVEL[level]
    label = "鋰電，另外判斷" if level == "鋰電另判" else level
    return (f'<span style="display: inline-flex; align-items: center; gap: 6px; background: {bg}; color: {fg}; '
            f'border-radius: 12px; padding: 3px 10px; font-size: 13px; font-weight: 700">'
            f'<span style="width: 9px; height: 9px; border-radius: 5px; background: {c}"></span>{label}</span>')


def car_rows(rows, near_id=None):
    out = []
    for _, r in rows.iterrows():
        hi = r["編號"] == near_id
        note = f'<div style="font-size: 12px; color: #5A6B66; margin-top: 2px">{r["備註"]}</div>' if r["備註"] else ""
        tag = '<span style="font-size: 11px; color: #0B6B53; margin-left: 6px">里程最接近</span>' if hi else ""
        out.append(
            f'<div style="display: flex; justify-content: space-between; align-items: center; gap: 10px; padding: 12px 14px; '
            f'border-bottom: 1px solid #E4EAE8; background: {"#EEF6F2" if hi else "#FFFFFF"}">'
            f'<div><div style="font-size: 15px; font-weight: 700">{r["編號"]}．約 {r["里程萬"]} 萬公里{tag}</div>'
            f'<div style="font-size: 12px; color: #5A6B66">{r["車款"]}．{r["出廠年"]} 年．{BAT[r["電池"]]}</div>{note}</div>'
            f'<div style="flex: none">{pill(r["等級"])}</div></div>')
    return '<div style="background: #FFFFFF; border-radius: 12px; overflow: hidden">' + "".join(out) + "</div>"


def band(k):
    if k < 10:
        return 0, 10, "10 萬以下", ("#E6F4EC", "#155E36", "里程還低，買之前量一次最安心")
    if k < 15:
        return 10, 15, "10–15 萬", ("#FFF4DA", "#7A5300", "建議量一次再買")
    if k < 20:
        return 15, 20, "15–20 萬", ("#FFF4DA", "#7A5300", "建議量一次再買")
    return 20, 999, "20 萬以上", ("#FFF4DA", "#7A5300", "里程高，好壞差很多，先量再買")


nimh = df[df["等級"] != "鋰電另判"]
lo, hi, band_name, (bg, fg, head) = band(km)
in_band = nimh[(nimh["里程萬"] >= lo) & (nimh["里程萬"] < hi)]
vc = in_band["等級"].value_counts()
parts = [f"{lv} {vc[lv]} 台" for lv in ("健康", "有衰退跡象", "明顯衰退", "待複量") if lv in vc]
band_txt = (f"所有車款裡，{band_name}我們量過 {len(in_band)} 台：" + "、".join(parts) + "。") if len(in_band) else ""

html = [f'<div style="max-width: 480px; margin: 0 auto; padding: 18px 18px 0; color: #10201C; font-family: &quot;Noto Sans TC&quot;, sans-serif; display: flex; flex-direction: column; gap: 12px">']
title = model if model != OTHER else "這款車"
html.append(f'<h2 style="margin: 0; font-size: 20px; font-weight: 900">{year} 年、{km} 萬公里的 {title}</h2>')
if model == OTHER:
    html.append('<div style="background: #FFFFFF; border-radius: 12px; padding: 14px 16px; font-size: 15px; line-height: 1.7">'
                '這款我們還沒量過，資料不夠，不硬拿別的車來比。可以照新手教學自己量，或' + ui.CONTACT_NAME + '問我們。</div>')
else:
    rows = df[df["車款"] == model].sort_values("里程萬")
    near = rows.iloc[(rows["里程萬"] - km).abs().argsort().iloc[0]]["編號"]
    n = len(rows)
    nr = rows[rows["編號"] == near].iloc[0]
    c, n_bg, n_fg = LEVEL[nr["等級"]]
    res = "鋰電池，另外判斷" if nr["等級"] == "鋰電另判" else nr["等級"]
    html.append(f'<div style="background: {n_bg}; border: 2px solid {c}; border-radius: 14px; padding: 16px; display: flex; flex-direction: column; gap: 4px">'
                f'<span style="font-size: 14px; color: #3B4A46">跟你里程最接近的同款車：約 {nr["里程萬"]} 萬公里</span>'
                f'<b style="font-size: 24px; line-height: 1.3; color: {n_fg}">大電池：{res}</b>'
                f'<span style="font-size: 14px; line-height: 1.6; color: #3B4A46">這是別人的車，不代表你那台也一樣。</span></div>')
    html.append(f'<h3 style="margin: 6px 0 0; font-size: 16px; font-weight: 700">我們量過 {n} 台 {model}</h3>')
    html.append(car_rows(rows, near))
    if n == 1:
        html.append('<p style="margin: 0; font-size: 13px; color: #5A6B66">只量過 1 台，參考就好。</p>')
    plat = rows["平台"].iloc[0]
    if plat:
        sib = nimh[(nimh["平台"] == plat) & (nimh["車款"] != model)].sort_values("里程萬")
        if len(sib):
            names = "、".join(df[df["平台"] == plat]["車款"].unique())
            html.append(f'<h3 style="margin: 10px 0 0; font-size: 16px; font-weight: 700">同一套油電系統的其他車</h3>'
                        f'<p style="margin: 0; font-size: 13px; line-height: 1.6; color: #5A6B66">{names} 用的是同一套油電系統，可以一起看。</p>')
            html.append(car_rows(sib))

(w_bg, w_fg), w_head, w_txt = warranty(year, km)
html.append(f'<div style="background: {w_bg}; border-radius: 12px; padding: 14px 16px; display: flex; flex-direction: column; gap: 6px">'
            f'<b style="font-size: 17px; color: {w_fg}">{w_head}</b>'
            f'<span style="font-size: 14px; line-height: 1.6; color: #3B4A46">{w_txt}</span>'
            f'<span style="font-size: 12px; line-height: 1.5; color: #5A6B66">粗略估算，實際以原廠查詢為準；營業車或跨年式的車可能不同。</span></div>')

html.append(f'<div style="background: {bg}; border-radius: 12px; padding: 14px 16px; display: flex; flex-direction: column; gap: 6px">'
            f'<b style="font-size: 17px; color: {fg}">{head}</b>'
            f'<span style="font-size: 14px; line-height: 1.6; color: #3B4A46">{band_txt}里程只是參考，同樣里程好壞都有，要量了才知道。</span></div>')

line = ui.line_url()
target = "_blank" if ui.LINE_URL else "_self"
html.append(f'''
<h3 style="margin: 10px 0 0; font-size: 16px; font-weight: 700">下一步</h3>
<a href="guide" target="_self" style="display: flex; flex-direction: column; gap: 4px; background: #10201C; color: #FFFFFF; text-decoration: none; border-radius: 14px; padding: 16px 18px">
<span style="font-size: 17px; font-weight: 900">自己量這一台</span>
<span style="font-size: 13px; color: #C9D6D1">看新手教學，用 Dr. Prius 錄影</span></a>
<a href="{line}" target="{target}" style="display: flex; justify-content: space-between; align-items: center; background: #FFFFFF; border: 1px solid #C9D6D1; color: #10201C; text-decoration: none; border-radius: 14px; padding: 14px 16px; font-size: 16px; font-weight: 500"><span>{ui.CONTACT_NAME}問我們這一台</span><span>›</span></a>
''')

chips = "".join(
    f'<span style="background: #FFFFFF; border: 1px solid #D5DDDA; border-radius: 14px; padding: 5px 10px; font-size: 13px">{m}．{c} 台</span>'
    for m, c in counts.items())
html.append(f'<h3 style="margin: 10px 0 0; font-size: 16px; font-weight: 700">我們量過的車款</h3>'
            f'<div style="display: flex; flex-wrap: wrap; gap: 6px">{chips}</div>')
html.append('<p style="margin: 8px 0 24px; padding-top: 14px; border-top: 1px solid #D5DDDA; font-size: 12px; line-height: 1.6; color: #5A6B66">'
            '每款只量了幾台，這是我們看到的結果，不是整個車款的統計。只看大電池；引擎、變頻器另外檢查。只用編號，不露車牌。</p>')
html.append("</div>")
ui.show_html("\n".join(html))
