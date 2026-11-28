"""Gera ../index.html, favicon.svg, robots.txt e sitemap.xml a partir de index.src.html.
Uso: python3 assets-src/build.py   (rodar dentro de <projeto>/site)
O _ferramentas/publicar.py troca SITE sozinho pelo domínio real da Vercel."""
import pathlib
HERE = pathlib.Path(__file__).resolve().parent; SITE_DIR = HERE.parent
SITE = "https://vitaosteria.vercel.app/"
OG_VER = 1
PREVIEW = True   # noindex enquanto for prévia

# Logo redesenhado em vetor (SVG) a partir do logo real da loja. Nunca recortar imagem do Instagram.
# VITA em geometria + OSTERIA e a mão traçados da arte original (logo_trace.py, docs/ig/02-hd.jpg).
VITA = (HERE / "logo-vita.svg").read_text(encoding="utf-8").strip()
MANO = (HERE / "logo-mano.svg").read_text(encoding="utf-8").strip()
import re as _re
_v = _re.search(r'<path class="lv"[^>]*/>', VITA).group(0).replace('style="fill:var(--lv,currentColor)"', 'fill="#fff"')
# favicon: VITA branco no círculo azul do perfil do Instagram
MARCA = ('<svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="50" fill="#062f6b"/>'
         '<g transform="translate(13.5 39) scale(.4)"><g transform="translate(-467 -1206)">' + _v + '</g></g></svg>')

def _vb(svg): return _re.search(r'viewBox="([^"]+)"', svg).group(1)
def _vb0(svg): return "0 0 " + " ".join(_vb(svg).split()[2:])   # <use> de symbol: o quadro começa em 0 0
def _sym(svg, id): return '<symbol id="%s" viewBox="%s">%s</symbol>' % (id, _vb(svg), _re.sub(r'^<svg[^>]*>|</svg>$', '', svg))
SPRITE = '<svg width="0" height="0" style="position:absolute" aria-hidden="true">' + _sym(VITA, "s-vita") + _sym(MANO, "s-mano") + '</svg>'
I = {
 "MARCA": MARCA,
 "SPRITE": SPRITE,
 "MANO_INLINE": MANO,
 "VITA": '<svg viewBox="%s" role="img" aria-label="Vita Osteria"><use href="#s-vita"/></svg>' % _vb0(VITA),
 "MANO": '<svg viewBox="%s" aria-hidden="true"><use href="#s-mano"/></svg>' % _vb0(MANO),
 "WA": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2zm5.2 14c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.4.6c-.1.1-.3.3-.1.6.7 1.1 1.5 1.8 2.6 2.4.3.1.5.1.6-.1l.8-1c.2-.2.4-.2.6-.1l1.9.9c.3.1.4.2.5.3.1.3.1.8-.1 1.4z"/></svg>',
 "PIN": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
 "TEL": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>',
 "IG": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/></svg>',
}
t = (HERE / "index.src.html").read_text(encoding="utf-8")
t = t.replace("{{SITE}}", SITE).replace("{{OG_VER}}", str(OG_VER)).replace("{{ROBOTS}}", '<meta name="robots" content="noindex">' if PREVIEW else "")
for k, v in I.items():
    t = t.replace("{{%s}}" % k, v)
assert "{{" not in t, "marcador sem valor: " + t[t.index("{{"):t.index("{{") + 30]
(SITE_DIR / "index.html").write_text(t, encoding="utf-8")
(SITE_DIR / "favicon.svg").write_text(MARCA.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1).replace(' aria-hidden="true"', ''), encoding="utf-8")
(SITE_DIR / "robots.txt").write_text(("User-agent: *\nDisallow: /\n" if PREVIEW else "User-agent: *\nAllow: /\n") + f"Sitemap: {SITE}sitemap.xml\n", encoding="utf-8")
(SITE_DIR / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE}</loc></url></urlset>\n', encoding="utf-8")
print("index.html", (SITE_DIR / "index.html").stat().st_size // 1024, "KB")
