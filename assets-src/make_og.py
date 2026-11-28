"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py"""
import pathlib
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
VITA = (HERE / "logo-vita.svg").read_text(encoding="utf-8")
MANO = (HERE / "logo-mano.svg").read_text(encoding="utf-8")
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@1,6..72,400&family=Schibsted+Grotesk:wght@400;600&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:630px;overflow:hidden;background:#062f6b;font-family:'Schibsted Grotesk',sans-serif;color:#fff;position:relative}}
body::before{{content:"";position:absolute;inset:0;background:radial-gradient(50% 70% at 30% 40%,rgba(201,174,124,.16),transparent 70%)}}
.l{{position:absolute;left:80px;top:70px;width:560px}}
.mano{{width:70px;--lr:#c9ae7c;--lh:#fff}}
.vita{{width:430px;margin-top:18px;--lv:#fff;--lo:#c9ae7c}}
svg{{display:block;width:100%;height:auto}}
h1{{font-family:'Newsreader',serif;font-style:italic;font-weight:400;font-size:46px;line-height:1.1;margin-top:26px}}
.b{{display:flex;gap:12px;margin-top:30px}}
.b span{{border:1.5px solid rgba(201,174,124,.6);border-radius:99px;padding:9px 20px;font-size:22px;font-weight:600}}
.b b{{color:#c9ae7c}}
.arch{{position:absolute;right:70px;top:46px;width:430px;height:584px;border-radius:999px 999px 0 0;border:1.5px solid rgba(201,174,124,.6);padding:12px 12px 0}}
.arch div{{width:100%;height:100%;border-radius:999px 999px 0 0;background:url({IMG}/risotto-scampi.jpg) center/cover}}
</style></head><body>
<div class="l"><div class="mano">{MANO}</div><div class="vita">{VITA}</div>
<h1>Cucina esperienziale<br>a Termoli</h1>
<div class="b"><span><b>4,6</b> su Google</span><span>Via Oberdan 3</span></div></div>
<div class="arch"><div></div></div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
