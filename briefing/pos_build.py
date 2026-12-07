"""Ajustes de marca aplicados DEPOIS do build da skill site-medico-dentista.

Uso (na raiz do repo):
  py <skill>/scripts/build.py briefing/briefing.json .
  py briefing/pos_build.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Libre+Caslon+Text:ital,wght@0,400;0,700;1,400'
         '&amp;display=swap" rel="stylesheet">')
LOGO = '<img src="img/logo.png" alt="" width="38" height="44">'

for name in ("index.html", "politica-de-privacidade.html"):
    p = ROOT / name
    html = p.read_text(encoding="utf-8")
    html = html.replace('"@type": "Physician"', '"@type": "HealthAndBeautyBusiness"')
    if "css/brand.css" not in html:
        html = html.replace('<link rel="stylesheet" href="css/style.css">',
                            f'<link rel="stylesheet" href="css/style.css">\n{FONTS}\n'
                            '<link rel="stylesheet" href="css/brand.css">', 1)
    html = html.replace('<span class="brand__mark">LK</span>', f'<span class="brand__mark">{LOGO}</span>')
    html = html.replace('<div class="preloader__mark">LK</div>',
                        '<div class="preloader__mark"><img src="img/logo.png" alt="" width="84" height="97"></div>')
    # favicon: troca o SVG gerado pelo logo
    start = html.find('<link rel="icon"')
    if start != -1:
        end = html.find(">", start) + 1
        html = html[:start] + ('<link rel="icon" type="image/png" href="img/favicon.png">\n'
                               '<link rel="apple-touch-icon" href="img/apple-touch-icon.png">') + html[end:]
    html = html.replace("Ver todas as avaliações", "Ver mais depoimentos no Instagram")
    # sem travessões (— e –) no site
    html = html.replace('title="Mapa — ', 'title="Mapa de ')
    html = html.replace("Política de privacidade — ", "Política de privacidade | ")
    html = html.replace(" — ", ", ").replace(" – ", ", ").replace("—", "-").replace("–", "-")
    assert "—" not in html and "–" not in html
    p.write_text(html, encoding="utf-8")
    print("ok", name)
