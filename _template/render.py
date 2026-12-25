"""Padrão visual @dbalternativa — gera as artes da semana.

Uso: python3 _template/render.py <pasta_saida> <arquivo_semana.json>

O JSON tem uma lista "pecas"; cada peça tem:
  arquivo  : nome do .jpg
  formato  : "post" (1080x1350) ou "story" (1080x1920)
  modelo   : "chamada" (tipográfico) | "foto" (foto real da loja no topo) | "oferta" (produto + preço)
  tag      : texto da etiqueta amarela (ex.: "Sexta-feira")
  titulo   : linhas do título; use *palavra* para destacar em amarelo; \n quebra linha
  sub      : frase de apoio
  chips    : lista curta de itens (opcional)
  foto     : caminho da foto (modelo "foto"), relativo à raiz do repositório
  preco    : ex. "19,99" (modelo "oferta" — só com oferta REAL enviada pelo Eduardo)
  alcool   : true se a peça fala de bebida alcoólica (adiciona aviso legal)
  desfoque : true/false para forçar ou tirar o embaçado da foto. Sem o campo, as fotos da lista
             FOTOS_COM_ALCOOL (álcool e tabacaria) saem embaçadas automaticamente (pedido do Eduardo, 15/12/2026).
"""
import sys, json, pathlib, base64, html, re
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
SPEC = json.loads(pathlib.Path(sys.argv[2]).read_text(encoding="utf-8"))

def data_uri(rel):
    p = ROOT / rel
    mime = "image/png" if p.suffix.lower() == ".png" else "image/jpeg"
    return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()

LOGO = data_uri("_assets/logo.png")

# Fotos em que aparece bebida alcoólica ou produto de tabacaria: saem embaçadas.
FOTOS_COM_ALCOOL = {"camara-fria.jpg", "geladeiras.jpg", "balcao-tabacaria.jpg",
                    "balcao-destilados-atendente.jpg", "vitrine-entrada.jpg", "vitrine-essencias.jpg",
                    "vitrine-narguile.jpg", "vitrine-chicletes.jpg"}

# Cores da marca: preto e amarelo da fachada, vermelho do logo.
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
:root{--preto:#0D0D0D;--amarelo:#FFC400;--vermelho:#D8261C;--cinza:#B9B9B9}
body{width:1080px;height:var(--h);overflow:hidden;background:var(--preto);color:#fff;
 font-family:'Poppins',sans-serif;position:relative}
.faixa{position:absolute;right:120px;top:-80px;width:34px;height:520px;background:var(--amarelo);
 transform:rotate(22deg);border-radius:4px}
.faixa.b{right:58px;top:-40px;height:380px;opacity:.35}
.wrap{position:absolute;inset:0;padding:var(--pad);display:flex;flex-direction:column}
.logo{width:250px;filter:drop-shadow(0 6px 14px rgba(0,0,0,.6))}
.tag{display:inline-block;background:var(--amarelo);color:var(--preto);font-weight:700;font-size:30px;
 padding:8px 24px;border-radius:8px;align-self:flex-start;margin-top:34px;text-transform:uppercase;letter-spacing:1px}
h1{font-family:'Inter Display','Inter',sans-serif;font-weight:900;font-size:var(--fs);line-height:1.04;
 letter-spacing:-3px;margin-top:26px;text-transform:uppercase}
h1 em{font-style:normal;color:var(--amarelo)}
.sub{font-size:38px;line-height:1.32;margin-top:28px;color:#E6E6E6;max-width:900px}
.chips{display:flex;flex-wrap:wrap;gap:14px;margin-top:34px}
.chip{border:3px solid var(--amarelo);color:#fff;font-size:29px;font-weight:500;padding:8px 24px;border-radius:999px}
.foto{position:absolute;left:0;top:0;width:1080px;height:var(--fh);overflow:hidden}
.fotoimg{position:absolute;inset:0;background-size:cover;background-position:center}
.foto:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(13,13,13,.15) 35%,var(--preto) 100%)}
.preco{display:flex;align-items:flex-start;gap:8px;margin-top:30px;color:var(--amarelo);font-family:'Inter Display',sans-serif;font-weight:900}
.preco small{font-size:56px;margin-top:22px}.preco b{font-size:190px;line-height:1;letter-spacing:-6px}
.foot{margin-top:auto;padding-top:28px}
.cta{display:flex;justify-content:space-between;align-items:flex-end;border-top:4px solid var(--amarelo);padding-top:26px}
.cta b{display:block;font-size:36px;font-weight:700;white-space:nowrap}
.cta span{font-size:27px;color:var(--cinza);white-space:nowrap}
.hr{text-align:right;white-space:nowrap}.hr b{color:var(--amarelo);font-size:46px}
.legal{font-size:20px;color:#8E8E8E;margin-top:18px;white-space:nowrap}
"""

# Enfeite de Natal (opcional, "enfeite": "natal"): gorro no logo, pisca-pisca no topo e estrelinhas.
CSS += """
.logobox{position:relative;align-self:flex-start;z-index:3}
.gorro{position:absolute;left:-58px;top:-64px;width:150px;transform:rotate(-28deg);filter:drop-shadow(0 6px 10px rgba(0,0,0,.55))}
.pisca{position:absolute;left:0;top:0;width:1080px;height:150px;z-index:2;pointer-events:none}
.estrela{position:absolute;z-index:1;color:var(--amarelo)}
"""
GORRO = """<svg class="gorro" viewBox="0 0 200 170" xmlns="http://www.w3.org/2000/svg">
 <path d="M22 128 C40 70 80 22 150 18 C172 17 186 30 182 52 C170 40 150 40 138 56 C120 80 132 112 140 128 Z" fill="#D8261C"/>
 <path d="M60 128 C74 84 104 48 150 30" stroke="#A81A12" stroke-width="7" fill="none" opacity=".5"/>
 <rect x="10" y="118" width="148" height="38" rx="19" fill="#F4F4F4"/>
 <circle cx="184" cy="56" r="17" fill="#F4F4F4"/>
</svg>"""

def pisca_pisca(h):
    cores = ["#FFC400", "#D8261C", "#FFFFFF", "#2FA84F"]
    pts, bulbs = [], []
    n = 15
    for i in range(n + 1):
        x = i * 1080 / n
        y = 34 + (34 if i % 2 else 0)
        pts.append((x, y))
    d = f"M{pts[0][0]:.0f} {pts[0][1]}"
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        d += f" Q{(x0+x1)/2:.0f} {max(y0, y1)+26} {x1:.0f} {y1}"
    for i in range(n):
        x = (pts[i][0] + pts[i+1][0]) / 2
        y = max(pts[i][1], pts[i+1][1]) + 13
        c = cores[i % len(cores)]
        bulbs.append(f'<g transform="translate({x:.0f} {y:.0f})"><circle r="22" fill="{c}" opacity=".28"/>'
                     f'<rect x="-6" y="-12" width="12" height="9" rx="2" fill="#444"/>'
                     f'<ellipse cx="0" cy="8" rx="10" ry="15" fill="{c}"/></g>')
    estrelas = "".join(
        f'<svg class="estrela" style="left:{x}px;top:{y}px;width:{s}px;opacity:{o}" viewBox="0 0 24 24">'
        f'<path d="M12 0 L14.5 9.5 L24 12 L14.5 14.5 L12 24 L9.5 14.5 L0 12 L9.5 9.5 Z" fill="currentColor"/></svg>'
        for x, y, s, o in [(940, 190, 46, .95), (1000, 300, 26, .7), (880, 330, 20, .55), (760, 200, 22, .6)])
    return (f'<svg class="pisca" viewBox="0 0 1080 150" xmlns="http://www.w3.org/2000/svg">'
            f'<path d="{d}" stroke="#6A6A6A" stroke-width="4" fill="none"/>{"".join(bulbs)}</svg>{estrelas}')

def titulo_html(t):
    t = html.escape(t)
    t = re.sub(r"\*(.+?)\*", r"<em>\1</em>", t)
    return t.replace("\n", "<br>")

def peca_html(p):
    story = p.get("formato") == "story"
    h = 1920 if story else 1350
    modelo = p.get("modelo", "chamada")
    fs = p.get("tamanho", 150 if story else 132)
    pad = "150px 84px 230px" if story else "70px 84px 64px"
    fh = 1000 if story else 700
    partes = []
    if modelo == "foto":
        embaca = p.get("desfoque", pathlib.Path(p["foto"]).name in FOTOS_COM_ALCOOL)
        filtro = "filter:blur(6px);transform:scale(1.06);" if embaca else ""
        partes.append(f'<div class="foto"><div class="fotoimg" style="{filtro}background-image:url({data_uri(p["foto"])})"></div></div>')
    else:
        partes.append('<div class="faixa"></div><div class="faixa b"></div>')
    natal = p.get("enfeite") == "natal"
    if natal:
        partes.append(pisca_pisca(h))
        corpo = [f'<div class="logobox"><img class="logo" src="{LOGO}">{GORRO}</div>']
    else:
        corpo = [f'<img class="logo" src="{LOGO}">']
    if modelo == "foto":
        corpo.append(f'<div style="height:{fh-430 if not story else fh-520}px"></div>')
    if p.get("tag"): corpo.append(f'<div class="tag">{html.escape(p["tag"])}</div>')
    corpo.append(f'<h1 style="--fs:{fs}px">{titulo_html(p["titulo"])}</h1>')
    if modelo == "oferta" and p.get("preco"):
        corpo.append(f'<div class="preco"><small>R$</small><b>{html.escape(p["preco"])}</b></div>')
    if p.get("sub"): corpo.append(f'<div class="sub">{html.escape(p["sub"])}</div>')
    if p.get("chips"):
        corpo.append('<div class="chips">' + "".join(f'<span class="chip">{html.escape(c)}</span>' for c in p["chips"]) + "</div>")
    legal = "Beba com moderação. Venda de bebidas alcoólicas proibida para menores de 18 anos." if p.get("alcool") else ""
    if story:
        foot = f"""<div class="foot"><div class="cta"><div><b>Entrega só pelo iFood</b><span style="display:block">Dúvidas: WhatsApp (61) 98341-7930</span><span style="display:block">QNP 36 CJ J LT 02 · Ceilândia Sul</span></div></div>
        {f'<div class="legal">{legal}</div>' if legal else ''}</div>"""
    else:
        foot = f"""<div class="foot"><div class="cta">
         <div><b>Entrega só pelo iFood</b><span style="display:block">Dúvidas: WhatsApp (61) 98341-7930</span><span style="display:block">QNP 36 CJ J LT 02 · Ceilândia Sul</span></div>
         <div class="hr"><span>Todos os dias</span><b style="display:block">até 00h</b></div></div>
        {f'<div class="legal">{legal}</div>' if legal else ''}</div>"""
    corpo.append(foot)
    body = "".join(partes) + f'<div class="wrap" style="--pad:{pad}">' + "".join(corpo) + "</div>"
    return h, f'<html><head><style>{CSS}</style></head><body style="--h:{h}px;--fh:{fh}px">{body}</body></html>'

with sync_playwright() as pw:
    b = pw.chromium.launch()
    for p in SPEC["pecas"]:
        h, doc = peca_html(p)
        pg = b.new_page(viewport={"width": 1080, "height": h})
        pg.set_content(doc); pg.wait_for_timeout(400)
        pg.screenshot(path=str(OUT / p["arquivo"]), type="jpeg", quality=88)
        pg.close()
    b.close()
print("ok")
