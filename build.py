"""Đóng gói KE Studio thành 1 file: dist/KE-Studio.html (logo nhúng sẵn, mở được trên mọi máy, không cần cài),
và phần Tạo video thành video/index.html (gốc: video studio Vietlink, đã đổi sang K-Embroidery).
Chạy: py build.py   (chỉ dùng thư viện có sẵn của Python)"""
import base64, json
from pathlib import Path

ROOT = Path(__file__).parent
DIST = ROOT / "dist"


def main():
    logo = "data:image/png;base64," + base64.b64encode((ROOT / "assets" / "logo-k-embroidery.png").read_bytes()).decode()
    icon = "data:image/png;base64," + base64.b64encode((ROOT / "assets" / "icon.png").read_bytes()).decode()
    html = (ROOT / "src" / "index.html").read_text(encoding="utf-8")
    js = (ROOT / "src" / "studio.js").read_text(encoding="utf-8")
    gen = (ROOT / "src" / "gen.js").read_text(encoding="utf-8")
    fabric = (ROOT / "src" / "fabric.js").read_text(encoding="utf-8")
    keys = (ROOT / "src" / "keys.js").read_text(encoding="utf-8")
    for m in ("/*__LOGO__*/", "/*__ICON__*/", "/*__STUDIO__*/"):
        assert m in html, m
    assert "</script" not in (js + gen + fabric + keys).lower(), "mã không được chứa thẻ </script>"
    html = html.replace("/*__STUDIO__*/", js).replace("/*__GEN__*/", gen).replace("/*__FABRIC__*/", fabric).replace("/*__KEYS__*/", keys).replace("/*__LOGO__*/", logo).replace("/*__ICON__*/", icon)
    DIST.mkdir(exist_ok=True)
    out = DIST / "KE-Studio.html"
    out.write_text(html, encoding="utf-8", newline="\n")
    # bản cho GitHub Pages: link web mở thẳng app
    (ROOT / "index.html").write_text(html, encoding="utf-8", newline="\n")
    print(out.name, "+ index.html", round(out.stat().st_size / 1024), "KB")
    build_video()


def uri(path, mime):
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()


def build_video():
    """Trang Tạo video: video/index.html. Phần video chạy cả trên trình duyệt (WebCodecs qua Mediabunny), cần https."""
    A = ROOT / "assets" / "video"
    # vị trí logo / WhatsApp trên khung 1080x1920 (người dùng đổi được trong app); số WhatsApp không cố định: mỗi người tự nhập
    brand = {"dark": "#14203A", "accent": "#438D41", "whatsappIcon": "#25D366", "number": "",
             "logo": {"left": 80, "top": 110, "width": 380, "opacity": 0.85},
             "whatsapp": {"right": 80, "top": 110, "size": 32, "opacity": 0.8}}
    logo_white = uri(A / "logo-white.png", "image/png")
    assets = {"logo": logo_white, "icon": uri(A / "whatsapp.svg", "image/svg+xml")}
    fonts = "".join(f"@font-face{{font-family:{fam};font-weight:{w};src:url({uri(A / f'montserrat-{w}.woff2', 'font/woff2')}) format('woff2');}}"
                    for fam, w in (("BrandHeavy", 800), ("BrandBold", 700)))
    V = ROOT / "video" / "src"
    vs = lambda n: (V / n).read_text(encoding="utf-8")
    html = vs("video.html")
    parts = {"/*__STYLE__*/": vs("style.html").replace("/*__FONTS__*/", fonts),
             "/*__ASSETS__*/": "const BRAND = " + json.dumps(brand, ensure_ascii=False) + ";\nconst ASSETS = " + json.dumps(assets) + ";",
             "/*__ENGINE__*/": vs("engine.js").replace("/*__CLASSIFIER__*/", "const CLASSIFIER = " + vs("classifier.json") + ";"),
             "/*__CAPCUT__*/": "const CAPCUT_T = " + vs("capcut_templates.json") + ";\n" + vs("capcut.js"),
             "/*__MEDIA__*/": vs("media.js") + "\n" + vs("capcut_fix.js"), "/*__UI__*/": vs("ui.js"),
             "/*__LOGO_SMALL__*/": logo_white}
    for marker, text in parts.items():
        assert html.count(marker) == 1, marker
        html = html.replace(marker, text)
    assert "</script" not in "".join(v for k, v in parts.items() if k not in ("/*__STYLE__*/",)).lower()
    out = ROOT / "video" / "index.html"
    out.write_text(html, encoding="utf-8", newline="\n")
    print("video/index.html", round(out.stat().st_size / 1024), "KB")


if __name__ == "__main__":
    main()
