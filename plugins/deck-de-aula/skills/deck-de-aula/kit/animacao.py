#!/usr/bin/env python3
# ===========================================================================
# animacao.py — slides animados (x-embed com <canvas> + JS) no estilo do kit (skill deck-de-aula).
#
#   from animacao import *
#   nova("decaimento")                                   # cria figuras/anim_decaimento.html a partir do MOLDE (uma vez)
#   animado(d, "decai", "Física · decaimento", "Metade some a cada meia-vida",
#           "decaimento", faixa(("Lei", "N = N₀ e^(−λt)"), ("Meia-vida", "t½ = ln 2 / λ", ACC)),
#           nota="[~60 s] (deixar a animação rodar) ... — Apoio: ...")
#
# A fonte da animação vive em figuras/anim_<nome>.html e é embutida INTEIRA no slide: a fonte é a verdade, e
# mede_slides.py confere que o slide e a fonte são idênticos. Regras em references/animacoes.md.
# ===========================================================================
import os, re
from deck_estilo import *

ANIM_W, ANIM_H = 1664, 420          # largura útil do slide; altura padrão (deixa ~150 px para a faixa de cartões)
TOPO = 301                          # y do corpo num slide de conteúdo com título de 1 linha (conferido por mede_slides.py)
LIMITE_KB = 16                      # o formato aceita x-embed de até 16 KB, no máximo 8 por slide
GUARDA = ("addEventListener('mousedown',e=>e.preventDefault(),true);"
          "addEventListener('focus',()=>{try{parent.focus()}catch(e){}});")
# Sem a GUARDA, um clique sobre a animação durante a apresentação dá foco de teclado ao x-embed, e o runtime do
# Slides desliga TODAS as animações do deck ("web embed disabled") até a página ser recarregada.

MOLDE = """<!doctype html><html><body style="margin:0;overflow:hidden"><canvas id="c"></canvas><script>%GUARDA%
const cv=document.getElementById('c'),g=cv.getContext('2d');const W0=%W%,H0=%H%;
function rs(){const d=devicePixelRatio||1;cv.width=innerWidth*d;cv.height=innerHeight*d;cv.style.width=innerWidth+'px';cv.style.height=innerHeight+'px';const s=Math.min(innerWidth/W0,innerHeight/H0);g.setTransform(d*s,0,0,d*s,0,0);}
rs();addEventListener('resize',rs);
const F='system-ui,-apple-system,"Segoe UI",sans-serif';const vg=(v,n)=>v.toFixed(n).replace('.',',').replace('-','−');
const DARK='%DARK%',BODY='%BODY%',ACC='%ACC%',BLUE='%BLUE%',LINE='%LINE%',MUTED='%MUTED%';
// FONTE DOS DADOS: [artigo, tabela, arquivo de simulação ou conta; ILUSTRATIVO se for modelo]
// Fases do ciclo (s): monta, mostra, conclui; o ciclo recomeça sozinho.
const T1=3,T2=6,TOT=T2+4;let t0;
function fr(now){if(t0===undefined)t0=now;let t=(now-t0)/1000;if(t>TOT){t0=now;t=0;}
g.clearRect(0,0,W0,H0);g.fillStyle='#FFFFFF';g.strokeStyle=LINE;g.lineWidth=2;g.beginPath();g.roundRect(1,1,W0-2,H0-2,16);g.fill();g.stroke();
g.font='600 26px '+F;g.textAlign='left';g.fillStyle=DARK;g.fillText(t<T2?'[O que a figura mostra]':'',24,44);
// ---- desenho: eixos, curvas, partículas; texto do canvas com no mínimo 24 px ----
// ---- conclusão em laranja, só na última fase ----
if(t>=T2){g.font='600 26px '+F;g.fillStyle=ACC;g.fillText('[A conclusão em uma frase]',24,44);}
requestAnimationFrame(fr);}
requestAnimationFrame(fr);
</script></body></html>
"""


def _cores(s):
    for k, v in {"DARK": DARK, "BODY": BODY, "ACC": ACC, "BLUE": BLUE, "LINE": LINE, "MUTED": MUTED}.items():
        s = s.replace(f"%{k}%", v)
    return s


def nova(nome, pasta="figuras", w=ANIM_W, h=ANIM_H):
    """Cria figuras/anim_<nome>.html a partir do MOLDE, se ainda não existir. Devolve o caminho."""
    os.makedirs(pasta, exist_ok=True)
    p = os.path.join(pasta, f"anim_{nome}.html")
    if not os.path.exists(p):
        open(p, "w", encoding="utf-8").write(_cores(MOLDE.replace("%GUARDA%", GUARDA)
                                                      .replace("%W%", str(w)).replace("%H%", str(h))))
        print("animação nova (preencher o desenho):", p)
    return p


def le_anim(nome, pasta="figuras"):
    """Lê figuras/anim_<nome>.html e confere guarda de foco, tamanho e ausência de rede."""
    p = os.path.join(pasta, f"anim_{nome}.html")
    h = open(p, encoding="utf-8").read().strip()
    assert GUARDA in h, f"{p}: falta a guarda de foco logo depois de <script> (ver animacao.GUARDA)"
    kb = len(h.encode()) / 1024
    assert kb <= LIMITE_KB, f"{p}: {kb:.1f} KB (limite {LIMITE_KB} KB por x-embed)"
    assert not re.search(r"\b(fetch|XMLHttpRequest|import\s*\(|src=['\"]https?:)", h), \
        f"{p}: a animação não pode buscar nada na rede (dados embutidos no próprio arquivo)"
    return h


def faixa(*cartoes):
    """Faixa de cartões curtos abaixo da animação: cartoes = (titulo, texto[, cor]); texto até ~105 caracteres."""
    itens = []
    for c in cartoes:
        tit, txt, cor = (c + (BLUE,))[:3]
        itens.append(f'<div style="flex:1; background:{CARD}; border:1px solid {LINE}; border-top:6px solid {cor}; '
                     f'border-radius:12px; padding:18px 28px; display:flex; flex-direction:column; gap:4px">'
                     f'<p style="font-size:26px; font-weight:600; color:{cor}">{tit}</p>'
                     f'<p style="{JUST}font-size:26px; line-height:1.35; color:{BODY}">{txt}</p></div>')
    return f'<div style="display:flex; gap:28px">{"".join(itens)}</div>'


def animado(d, sid, eyebrow, titulo, nome, *abaixo, h=ANIM_H, nota="", pasta="figuras", complemento=False):
    """Slide de conteúdo com a animação figuras/anim_<nome>.html fixada logo abaixo do título.

    O título tem de caber em UMA linha (≤ ~35 caracteres a 64 px): o x-embed é fixado em y = TOPO, e um título de
    duas linhas o empurraria para cima da animação. No fluxo vai um espaçador da mesma altura, para o que vem
    `abaixo` (faixa de cartões) cair logo depois da animação. Abaixo, o conteúdo tem de terminar até y = 920.
    """
    html = le_anim(nome, pasta)
    espaco = f'<div style="flex:none; width:{ANIM_W}px; height:{h}px"></div>'
    emb = f'<x-embed style="position:absolute; left:128px; top:{TOPO}px; width:{ANIM_W}px; height:{h}px">{html}</x-embed>'
    d.conteudo(sid, eyebrow, titulo, espaco, *abaixo, emb, nota=nota, complemento=complemento)
