#!/usr/bin/env python3
# ===========================================================================
# gera_equacoes_svg.py — equações da aula como SVG vetorial inline (skill deck-de-aula).
# LuaLaTeX + unicode-math com Garamond-Math; glifos convertidos em contornos (dvisvgm --no-fonts): o SVG não
# depende de fonte instalada e exporta igual para PDF/PPTX. Cor = azul-marinho do estilo (DARK #1C2A3A).
#
# Uso: python3 gera_equacoes_svg.py → equacoes/svg/<nome>.svg e equacoes/tamanhos_svg.json
# A lista fica em equacoes.py (nesta pasta): EQ = {nome: ("g" | "m" | "s" | "t", r"LaTeX"[, corpo_px])}
#   "g" = equação principal em eqbox (corpo 44 px); "m" = coluna lateral de figura (corpo 34 px).
#   "s" = símbolo no texto corrido (corpo 32 px, para texto de 26–30 px); "t" = símbolo no título (corpo 64 px).
#   O formato de slide não aceita <sub> nem <svg> dentro de <p>/<li>/<h2>: o símbolo vai numa linha flex
#   align-items:baseline AO LADO do texto (blocos.linha_sim / titulo_sim). Ele sai com
#   style="transform:translateY(<descida>px)", com a descida da caixa informada pelo próprio TeX, para que a sua
#   linha de base (e não a borda de baixo do SVG) fique na linha do texto.
#   Um terceiro elemento opcional troca o corpo (ex.: ("s", r"S_K", 36) para texto de 34 px).
# Requer lualatex e dvisvgm (TeX Live) e as fontes EB Garamond e Garamond-Math (pacotes ebgaramond, garamond-math).
# Vírgula decimal em LaTeX: 0{,}25. Nomes distintos também em minúsculas (o disco do Mac não diferencia).
# Limite do formato de slide: 52 KB por <svg>; equações longas → divida em duas.
# ===========================================================================
import os, re, sys, subprocess, json, tempfile, shutil

AQUI = os.path.dirname(os.path.abspath(__file__))
SVG = os.path.join(AQUI, "svg"); os.makedirs(SVG, exist_ok=True)
CORPO = {"g": 44, "m": 34, "s": 32, "t": 64}
EM_LINHA = {"s", "t"}
sys.path.insert(0, AQUI)
from equacoes import EQ                 # lista do projeto

TEX = r"""\documentclass[border=1pt,12pt]{standalone}
\usepackage{amsmath}\usepackage{unicode-math}\usepackage{xcolor}
\setmainfont{EB Garamond}\setmathfont{Garamond-Math}
\definecolor{ink}{HTML}{1C2A3A}
\begin{document}\color{ink}$\displaystyle %s$\end{document}
"""
# Em linha: estilo de texto, e o TeX informa a profundidade da caixa (pt) abaixo da linha de base.
TEX_LINHA = TEX.replace(r"\begin{document}\color{ink}$\displaystyle %s$\end{document}",
                        r"\begin{document}\sbox0{\color{ink}$%s$}\typeout{PROF=\the\dp0}\usebox0\end{document}")


def limpa(svg, nome, K, prof=None):
    """SVG do dvisvgm → SVG inline no subconjunto do slide (px, ids únicos, href local)."""
    x0, y0, w, h = map(float, re.search(r"viewBox='([^']+)'", svg).group(1).split())
    corpo = svg[svg.index(">", svg.index("<svg")) + 1: svg.rindex("</svg>")]
    corpo = re.sub(r"<!--.*?-->", "", corpo, flags=re.S)
    corpo = re.sub(r"id='([^']+)'", lambda m: f"id='{nome}-{m.group(1)}'", corpo)
    corpo = re.sub(r"xlink:href='#([^']+)'", lambda m: f"href='#{nome}-{m.group(1)}'", corpo)
    W, H = round(w * K), round(h * K)
    st = "" if prof is None else f" style='transform:translateY({prof * K:.1f}px)'"
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'{st}>"
            f"<g transform='scale({K:.5f}) translate({-x0:.4f} {-y0:.4f})'>{corpo.strip()}</g></svg>"), W, H


if __name__ == "__main__":
    assert len({n.lower() for n in EQ}) == len(EQ), "nomes de equação que só diferem na maiúscula colidem no Mac"
    tam, tmp = {}, tempfile.mkdtemp()
    for nome, (esc, expr, *corpo) in EQ.items():
        K = (corpo[0] if corpo else CORPO[esc]) / 12     # documento em 12 pt → px por pt
        linha = esc in EM_LINHA
        open(os.path.join(tmp, nome + ".tex"), "w").write((TEX_LINHA if linha else TEX) % expr)
        r = subprocess.run(["lualatex", "--output-format=dvi", "-interaction=nonstopmode", "-halt-on-error", nome + ".tex"],
                           cwd=tmp, capture_output=True, text=True)
        if r.returncode:
            print("ERRO", nome); print(r.stdout[-800:]); continue
        subprocess.run(["dvisvgm", "--no-fonts", "--exact-bbox", "--optimize", "--precision=3",
                        nome + ".dvi", "-o", nome + ".svg"], cwd=tmp, check=True, capture_output=True)
        m = re.search(r"PROF=([\d.]+)pt", r.stdout) if linha else None
        svg, W, H = limpa(open(os.path.join(tmp, nome + ".svg")).read(), nome, K,
                          (float(m.group(1)) if m else 0.0) if linha else None)
        open(os.path.join(SVG, nome + ".svg"), "w").write(svg)
        tam[nome] = [W, H]
        kb = len(svg.encode()) / 1024
        print(f"{nome:12s} {W}×{H} px  {kb:.1f} KB" + ("  ← ACIMA DE 52 KB: divida a equação" if kb > 52 else ""))
    shutil.rmtree(tmp)
    json.dump(tam, open(os.path.join(AQUI, "tamanhos_svg.json"), "w"), indent=1)
