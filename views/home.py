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
ui.show_html(s)
