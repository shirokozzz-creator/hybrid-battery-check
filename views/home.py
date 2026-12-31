import ui

PHOTOS = ui.ROOT / "assets" / "photos"


def photo(stem: str, caption: str) -> str:
    """有照片就放；還沒放照片就整格不顯示。"""
    for ext in (".jpg", ".jpeg", ".png"):
        p = PHOTOS / (stem + ext)
        if p.exists():
            return (f'<img src="{ui.data_uri(p)}" alt="{caption}" '
                    f'style="width: 100%; border-radius: 14px; display: block">')
    return ""


s = ui.snippet("home.html")
s = s.replace("@@PHOTO_ME@@", photo("me_measuring", "在車上量電池"))


def bars(hs, color):
    return "".join(f'<i style="height:{h}px;background:{color}"></i>' for h in hs)


# 25 台：17 健康、4 有衰退跡象、2 明顯衰退、2 還不能下結論（待複量、鋰電）。量新車要改這裡和 home.html 的台數。
dots = [("#3FBF7F", 17), ("#F2B632", 4), ("#F0603A", 2), ("#5F746D", 2)]
s = s.replace("@@DOTS@@", "".join(f'<i style="background:{c}"></i>' * n for c, n in dots))
s = s.replace("@@BARS_OK@@", bars([44, 45, 44, 45, 43, 45, 44, 45, 44], "#1F8A4C"))
s = s.replace("@@BARS_NG@@", bars([10, 23, 30, 42, 30, 21, 19, 21, 16, 21, 7], "#C2410C"))
s = s.replace("@@DOCS@@", ui.DOCS_URL)
ui.show_html(s)
