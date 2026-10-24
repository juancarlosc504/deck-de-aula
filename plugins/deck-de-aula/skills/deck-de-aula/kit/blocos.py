#!/usr/bin/env python3
# ===========================================================================
# blocos.py — blocos de aula sobre o deck_estilo.py (skill deck-de-aula).
# card/num_esq alinhados à esquerda, lado, pergunta, cadeia, parte, coluna, mini, referencias,
# eq/eqbox (equações SVG), capa_sem_autor (fora da contagem), tabela_al (alinhamento por coluna).
# ===========================================================================
from deck_estilo import *

# Identificação padrão da capa (sobrescreva no gerador da aula se outro autor):
AUTOR = "[Nome do autor]"
INST = "[Titulação]<br>[Instituição]"

_card = card


def card(*a, **k):
    """card() alinhado à esquerda: em caixas estreitas o justificado abre espaços demais."""
    return _card(*a, **k).replace(JUST, "")


def num_esq(*a, **k):
    return numero(*a, **k).replace(JUST, "")


def lado(*b, tam=28):
    return "".join(para(x, tam=tam) for x in b)


def pergunta(texto, rotulo="Pergunta para a turma", tam=36):
    return (f'<div style="background:{CARD}; border:1px solid {LINE}; border-left:8px solid {ACC}; border-radius:12px; '
            f'padding:28px 36px; display:flex; flex-direction:column; gap:10px">'
            f'<p style="font-size:24px; font-weight:600; letter-spacing:3px; color:{ACC}; text-transform:uppercase">{rotulo}</p>'
            f'<p style="font-family:{SERIF}; font-size:{tam}px; line-height:1.3; color:{DARK}">{texto}</p></div>')


def cadeia(itens, colunas=4, destaque=(), tam=30):
    """Sequência numerada em grade (lê-se da esquerda para a direita, linha a linha)."""
    caixas = []
    for i, t in enumerate(itens, 1):
        esc = i in destaque
        bg, fg, nc = (DARK, LIGHT, ACCL) if esc else (CARD, DARK, ACC)
        caixas.append(f'<div style="display:flex; gap:20px; align-items:center; background:{bg}; border:1px solid {LINE}; '
                      f'border-radius:12px; padding:22px 26px">'
                      f'<p style="font-family:{SERIF}; font-size:44px; font-weight:600; line-height:1; color:{nc}">{i}</p>'
                      f'<p style="font-size:{tam}px; font-weight:600; line-height:1.2; color:{fg}">{t}</p></div>')
    return grade(*caixas, colunas=colunas, gap=20)


def parte(titulo, texto, cor=BLUE, larg=470):
    """Linha de largura total: título à esquerda, descrição ao lado."""
    return (f'<div style="display:flex; gap:40px; align-items:center; background:{CARD}; padding:20px 36px; '
            f'border:1px solid {LINE}; border-left:8px solid {cor}; border-radius:12px">'
            f'<h3 style="font-size:30px; font-weight:600; line-height:1.2; color:{DARK}; width:{larg}px">{titulo}</h3>'
            f'<p style="flex:1; {JUST}font-size:28px; line-height:1.4; color:{BODY}">{texto}</p></div>')


def coluna(*itens, gap=18):
    return f'<div style="display:flex; flex-direction:column; gap:{gap}px">{"".join(itens)}</div>'


def mini(titulo, texto, cor=BLUE):
    """Card compacto (grades de 4)."""
    return (f'<div style="display:flex; flex-direction:column; gap:10px; background:{CARD}; padding:26px 28px; '
            f'border:1px solid {LINE}; border-top:6px solid {cor}; border-radius:12px">'
            f'<h3 style="font-size:30px; font-weight:600; line-height:1.2; color:{DARK}">{titulo}</h3>'
            f'<p style="font-size:26px; line-height:1.4; color:{BODY}">{texto}</p></div>')


def referencias(d, sid, refs, nota):
    d.conteudo(sid, "Referências", "Referências",
               '<div style="display:flex; flex-direction:column; gap:12px">' + "".join(para(r, tam=24) for r in refs) + "</div>",
               nota=nota)


# ---- equações em SVG vetorial (equacoes/gera_equacoes_svg.py: LuaLaTeX + Garamond-Math)
import os as _os
EQDIR = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "equacoes", "svg")


def eq(nome, alt):
    """SVG inline da equação; alt vira aria-label (o que um leitor de tela lê)."""
    svg = open(_os.path.join(EQDIR, nome + ".svg"), encoding="utf-8").read()
    return svg.replace("<svg ", f"<svg aria-label='Equação: {alt}' ", 1)


def sim(nome, alt):
    """Símbolo (escala "s" ou "t" de equacoes.py): S_K, G_L, g_L(r). Não vai DENTRO de <p>/<li>/<h2> (o formato
    recusa <svg> em bloco de texto e não tem <sub>): use linha_sim ou titulo_sim. alt vira aria-label."""
    svg = open(_os.path.join(EQDIR, nome + ".svg"), encoding="utf-8").read()
    return svg.replace("<svg ", f"<svg aria-label='{alt}' ", 1)


def linha_sim(nome, alt, texto, tam=28, cor=BODY, marcador=""):
    """Linha que começa por um símbolo: [marcador] [símbolo] texto, alinhados pela linha de base.
    marcador="•" imita item de lista. Índice no meio da frase: Unicode (r₀, θ₀, tᵢ) ou reescreva a frase."""
    st = f"font-size:{tam}px; line-height:1.45; color:{cor}"
    m = f'<p style="{st}; width:{round(tam * 1.3)}px">{marcador}</p>' if marcador else ""
    return (f'<div style="display:flex; align-items:baseline">{m}{sim(nome, alt)}'
            f'<p style="{st}; flex:1">{texto}</p></div>')


def titulo_sim(nome, alt, resto, largura=1350):
    """Título que começa por um símbolo de escala "t": resto começa por ':' ou por espaço não separável (\u00a0)."""
    return (f'<div style="display:flex; align-items:baseline; width:{largura}px">{sim(nome, alt)}'
            f'<h2 style="font-family:{SERIF}; font-size:64px; font-weight:600; line-height:1.1; color:{DARK}; flex:1">{resto}</h2></div>')


def eqbox(*svgs, gap=64):
    """Caixa de equação no estilo do fbox (filete laranja à esquerda), com uma ou mais equações lado a lado."""
    return (f'<div style="background:{CARD}; border:1px solid {LINE}; border-left:8px solid {ACC}; border-radius:12px; '
            f'padding:28px 40px; display:flex; align-items:center; gap:{gap}px">{"".join(svgs)}</div>')


def capa_sem_autor(d, sid, eyebrow, titulo, subtitulo, nota=""):
    """Cópia da capa do deck sem nome, titulação e instituição; um espaçador mantém o título na mesma altura."""
    d.nao_conta.add(sid)
    d._add(sid, f'''<section id="{sid}" data-transition="fade" style="background:{DARK}; color:{LIGHT}; font-family:{SANS}; padding:128px; display:flex; flex-direction:column; justify-content:space-between">
<p style="font-size:28px; font-weight:600; letter-spacing:3px; color:{ACCL}; text-transform:uppercase">{eyebrow}</p>
<div style="display:flex; flex-direction:column; gap:32px">
<h1 style="font-family:{SERIF}; font-size:104px; font-weight:600; line-height:1.05; color:{LIGHT}; width:1600px">{titulo}</h1>
<p style="{JUST}font-size:40px; line-height:1.35; color:{LIGHTBODY}; width:1500px">{subtitulo}</p>
</div>
<div style="height:128px"></div>
<aside>{nota}</aside>
</section>
''')


def tabela_al(cab, linhas, larguras, al_cab, al_cel, tam=28):
    """Tabela do estilo com alinhamento escolhido por coluna: al_cab para o cabeçalho, al_cel para as células."""
    th = "".join(f'<th style="width:{w}%; text-align:{a}; color:{LIGHT}; padding:12px 18px">{h}</th>'
                 for h, w, a in zip(cab, larguras, al_cab))
    trs = "".join((f'<tr style="background:{BG2}">' if k % 2 else "<tr>")
                  + "".join(f'<td style="text-align:{a}; padding:12px 18px">{c}</td>' for c, a in zip(r, al_cel)) + "</tr>"
                  for k, r in enumerate(linhas))
    return f'<table style="font-size:{tam}px; color:{DARK}; font-family:{SANS}"><tr style="background:{DARK}">{th}</tr>{trs}</table>'
