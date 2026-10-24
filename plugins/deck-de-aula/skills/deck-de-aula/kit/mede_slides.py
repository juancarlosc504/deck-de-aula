#!/usr/bin/env python3
# ===========================================================================
# mede_slides.py — mede slides no Chrome headless (skill deck-de-aula).
# Uso: python3 mede_slides.py <pasta-do-deck> [id1 id2 ...] [--todos] [--figuras figuras] [--limite 920]
#   <pasta-do-deck> contém project/deck.json e project/slides/*.html. Sem ids: mede os slides com x-embed.
#
# Para cada slide: número de linhas do título (h2), onde termina o conteúdo do fluxo (limite padrão 920, acima do
# rodapé) e, nos slides animados, se cada x-embed está alinhado ao espaçador do fluxo (mesma altura, mesmo y) e se
# o script embutido é idêntico a uma fonte figuras/anim_*.html. Elementos fixados (position:absolute) não entram no
# "fundo"; o x-embed vira <iframe srcdoc> para a página carregar como no Slides. Fontes do deck.json (Google Fonts).
# Código de saída 1 se algum slide passar do limite, tiver título em 2 linhas num slide animado ou x-embed desalinhado.
# Não substitui olhar o slide: mede caixas, não sobreposição dentro do canvas (para isso, quadro_anim.py).
# ===========================================================================
import argparse, html, json, re, subprocess, sys, tempfile
from pathlib import Path
from quadro_anim import chrome

ap = argparse.ArgumentParser()
ap.add_argument("pasta")
ap.add_argument("ids", nargs="*")
ap.add_argument("--todos", action="store_true")
ap.add_argument("--figuras", help="pasta das fontes anim_*.html (padrão: <pasta>/figuras ou <pasta>/../figuras)")
ap.add_argument("--limite", type=int, default=920)
a = ap.parse_args()

raiz = Path(a.pasta).resolve()
deck = json.loads((raiz / "project/deck.json").read_text(encoding="utf-8"))
SL = raiz / "project/slides"
fig = Path(a.figuras).resolve() if a.figuras else next((p for p in (raiz / "figuras", raiz.parent / "figuras") if p.exists()), None)
fontes = {f.read_text(encoding="utf-8").strip() for f in fig.glob("anim_*.html")} if fig else set()

EMBED = re.compile(r"<x-embed([^>]*)>(.*?)</x-embed>", re.S)
links = "".join(f'<link href="{f["href"]}" rel="stylesheet">' for f in deck.get("faces", {}).values() if f.get("href"))
CSS = ("html,body{margin:0} section{width:1920px;height:1080px;box-sizing:border-box;position:relative;overflow:hidden}"
       " p,h1,h2,h3,ul,ol,table{margin:0} aside{display:none}")
JS = """<script>document.fonts.ready.then(()=>setTimeout(()=>{const S=document.querySelector('section'),s=S.getBoundingClientRect();
const r={fluxo:[],emb:[],h2:null};
for(const e of S.children){const b=e.getBoundingClientRect(),cs=getComputedStyle(e);
 if(e.tagName==='ASIDE')continue;
 if(e.tagName==='IFRAME'){r.emb.push([Math.round(b.top-s.top),Math.round(b.height)]);continue;}
 if(cs.position==='absolute')continue;
 r.fluxo.push([e.tagName,Math.round(b.top-s.top),Math.round(b.bottom-s.top),e.children.length,Math.round(b.height)]);
 if(e.tagName==='H2'){const lh=parseFloat(cs.lineHeight)||parseFloat(cs.fontSize)*1.2;r.h2=[Math.round(b.top-s.top),Math.round(b.bottom-s.top),Math.round(b.height/lh)];}}
document.title=JSON.stringify(r);},300));</script>"""

ids = deck["order"] if a.todos else (a.ids or [s for s in deck["order"] if "<x-embed" in (SL / f"{s}.html").read_text(encoding="utf-8")])
exe, ruim = chrome(), 0
with tempfile.TemporaryDirectory() as tmp:
    for sid in ids:
        t = (SL / f"{sid}.html").read_text(encoding="utf-8")
        embs = [m.group(2).strip() for m in EMBED.finditer(t)]
        t = EMBED.sub(lambda m: f'<iframe{m.group(1).replace("style=\"", "style=\"border:0;")} srcdoc="{html.escape(m.group(2))}"></iframe>', t)
        pg = Path(tmp) / f"{sid}.html"
        pg.write_text(f'<!doctype html><html><head><meta charset="utf-8">{links}<style>{CSS}</style></head><body>{t}{JS}</body></html>',
                      encoding="utf-8")
        dom = subprocess.run([exe, "--headless=new", "--disable-gpu", "--window-size=1920,1080", "--virtual-time-budget=12000",
                              "--dump-dom", f"file://{pg}"], capture_output=True, text=True).stdout
        m = re.search(r"<title>([^<]*)</title>", dom)
        if not m:
            print(f"{sid}: falhou a medição"); ruim += 1; continue
        r = json.loads(html.unescape(m.group(1)))
        fundo = max((c[2] for c in r["fluxo"]), default=0)
        av = []
        if r["h2"] and r["h2"][2] > 1 and embs:
            av.append(f"título em {r['h2'][2]} linhas (slide animado pede 1)")
        if fundo > a.limite:
            av.append(f"conteúdo até {fundo} (> {a.limite})")
        for top, h in r["emb"]:
            esp = [c for c in r["fluxo"] if c[0] == "DIV" and c[3] == 0 and abs(c[4] - h) <= 1]
            if not esp:
                av.append(f"x-embed (y {top}, h {h}) sem espaçador da mesma altura no fluxo")
            elif min(abs(c[1] - top) for c in esp) > 2:
                av.append(f"x-embed em y {top}, espaçador em y {esp[0][1]}: ajuste o top para {esp[0][1]}")
        sem = [i for i, e in enumerate(embs, 1) if fontes and e not in fontes]
        if sem:
            av.append(f"x-embed {', '.join(map(str, sem))} diferente de qualquer figuras/anim_*.html")
        ruim += bool(av)
        h2 = f"título {r['h2'][2]} linha(s)" if r["h2"] else "sem h2"
        print(f"{sid}: {h2}, fundo {fundo}" + (f", {len(embs)} animação(ões)" if embs else "") +
              (" -> " + "; ".join(av) if av else " ok"))
sys.exit(1 if ruim else 0)
