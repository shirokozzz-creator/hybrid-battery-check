import ui

PHOTOS = ui.ROOT / "assets" / "photos"


def photo(stem: str, caption: str) -> str:
    """有實拍照片就放照片；還沒放照片就整格不顯示。"""
    for ext in (".jpg", ".jpeg", ".png"):
        p = PHOTOS / (stem + ext)
        if p.exists():
            return (f'<img src="{ui.data_uri(p)}" alt="{caption}" '
                    f'style="width: 100%; border-radius: 10px; display: block">')
    return ""


s = ui.snippet("guide.html")
s = s.replace("@@DRPRIUS@@", ui.data_uri(ui.ROOT / "assets" / "drprius_annotated.png"))
s = s.replace("@@PHOTO_PORT@@", photo("obd_port", "OBD 插座位置實拍"))
s = s.replace("@@PHOTO_PLUG@@", photo("obd_plugged", "接頭插上去的樣子"))
ui.show_html(s)
