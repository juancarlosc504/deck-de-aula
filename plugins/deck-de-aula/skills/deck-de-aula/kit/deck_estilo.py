#!/usr/bin/env python3
# ===========================================================================
# deck_estilo.py — kit do estilo de deck (Slides do claude.ai).
# Paleta creme/azul-marinho/laranja, Source Serif 4 + IBM Plex Sans,
# canvas 1920x1080, margens de 128 px, rodapé com numeração automática.
#
# Uso mínimo:
#   from deck_estilo import *
#   d = Deck("Título do deck", rodape="Minha aula", raiz="deck")
#   d.capa("EYEBROW", "Título", "Subtítulo", "Autor", "Instituição", nota="...")
#   d.conteudo("id", "Eyebrow", "Título", corpo=row(card("A", "texto"), card("B", "texto")), nota="...")
#   d.salva(secoes={"s1": ("Descrição da seção", "id_do_primeiro_slide")})
# Depois publique deck/project/ no artifact (ver SKILL.md).
# Figuras em matplotlib: chame estilo_figuras() antes de plotar.
# ===========================================================================
import json, os, datetime

# ---- tokens do estilo ----
BG, BG2, DARK, BODY = "#F6F3EC", "#EAE5D9", "#1C2A3A", "#4A5462"
ACC, BLUE, CARD, LINE = "#A34A1C", "#2F5D8A", "#FCFAF5", "#DDD5C5"
LIGHT, LIGHTBODY, ACCL = "#F6F3EC", "#C9D3DC", "#E3A77F"
MUTED = "#6B7280"
JUST = "text-align:justify; "   # todo texto de corpo justificado (regra do estilo)
SERIF = "'Source Serif 4', Georgia, serif"
SANS = "'IBM Plex Sans', Arial, sans-serif"
FACES = {"source-serif-4": {"family": "Source Serif 4",
                            "href": "https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,wght@0,400..700;1,400..700&display=swap"},
         "ibm-plex-sans": {"family": "IBM Plex Sans",
                           "href": "https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:ital,wght@0,400;0,600;1,400&display=swap"}}
# Escala tipográfica: 104 (números) / 64 (títulos) / 36 (h3) / 28–30 (corpo) / 24 (rótulos)

_PAG = "@@PAG@@"   # substituído por "n / N" em salva()


# ---- blocos ----
def card(titulo, texto, cor=BLUE, tam=28, ttam=36):
    return (f'<div style="flex:1; display:flex; flex-direction:column; gap:14px; background:{CARD}; padding:36px; '
            f'border:1px solid {LINE}; border-top:6px solid {cor}; border-radius:12px">'
            f'<h3 style="font-size:{ttam}px; font-weight:600; line-height:1.2; color:{DARK}">{titulo}</h3>'
            f'<p style="{JUST}font-size:{tam}px; line-height:1.45; color:{BODY}">{texto}</p></div>')


def row(*itens, gap=32):
    return f'<div style="display:flex; gap:{gap}px">{"".join(itens)}</div>'


def grade(*itens, colunas=3, gap=24):
    return f'<div style="display:grid; grid-template-columns:repeat({colunas}, 1fr); gap:{gap}px">{"".join(itens)}</div>'


def para(texto, tam=30, cor=BODY, largura=None):
    w = f" width:{largura}px;" if largura else ""
    return f'<p style="{JUST}font-size:{tam}px; line-height:1.45; color:{cor};{w}">{texto}</p>'


def formula(texto, tam=48):
    return f'<p style="font-family:{SERIF}; font-size:{tam}px; line-height:1.3; color:{DARK}">{texto}</p>'


def fbox(*linhas, tam=48):
    """Caixa de equação com filete laranja à esquerda."""
    return (f'<div style="background:{CARD}; border:1px solid {LINE}; border-left:8px solid {ACC}; border-radius:12px; '
            f'padding:32px 40px; display:flex; flex-direction:column; gap:14px">{"".join(formula(l, tam) for l in linhas)}</div>')


def tabela(cab, linhas, larguras, tam=28):
    """Primeira coluna à esquerda, demais centralizadas; cabeçalho escuro; linhas alternadas."""
    al = lambda i: "left" if i == 0 else "center"
    th = "".join(f'<th style="width:{w}%; text-align:{al(i)}; color:{LIGHT}; padding:12px 18px">{h}</th>'
                 for i, (h, w) in enumerate(zip(cab, larguras)))
    trs = "".join((f'<tr style="background:{BG2}">' if k % 2 else "<tr>")
                  + "".join(f'<td style="text-align:{al(i)}; padding:12px 18px">{c}</td>' for i, c in enumerate(r)) + "</tr>"
                  for k, r in enumerate(linhas))
    return f'<table style="font-size:{tam}px; color:{DARK}; font-family:{SANS}"><tr style="background:{DARK}">{th}</tr>{trs}</table>'


def numero(num, legenda, cor=DARK, tam=104):
    """Card com número grande + legenda (use 2–3 lado a lado com row())."""
    return (f'<div style="flex:1; display:flex; flex-direction:column; gap:12px; background:{CARD}; padding:40px; '
            f'border:1px solid {LINE}; border-radius:12px">'
            f'<p style="font-family:{SERIF}; font-size:{tam}px; font-weight:600; line-height:1; color:{cor}">{num}</p>'
            f'<p style="{JUST}font-size:28px; line-height:1.4; color:{BODY}">{legenda}</p></div>')


def passo(n, texto, tam=34):
    """Linha numerada para deduções passo a passo."""
    return (f'<div style="display:flex; gap:28px; align-items:center; background:{CARD}; border:1px solid {LINE}; '
            f'border-radius:12px; padding:20px 32px">'
            f'<p style="font-family:{SERIF}; font-size:48px; font-weight:600; color:{ACC}; width:48px">{n}</p>'
            f'<p style="flex:1; {JUST}font-family:{SERIF}; font-size:{tam}px; line-height:1.35; color:{DARK}">{texto}</p></div>')


def passos(*textos):
    return '<div style="display:flex; flex-direction:column; gap:16px">' + "".join(passo(i, t) for i, t in enumerate(textos, 1)) + '</div>'


def figura(src, alt, lateral, w=980, h=600):
    """Imagem à esquerda (fundo branco) + coluna de texto à direita. src = url /_blob/<id>."""
    return (f'<div style="display:flex; gap:48px; align-items:center">'
            f'<img src="{src}" alt="{alt}" style="width:{w}px; height:{h}px; object-fit:contain; background:#FFFFFF; '
            f'border:1px solid {LINE}; border-radius:12px">'
            f'<div style="flex:1; display:flex; flex-direction:column; gap:24px">{lateral}</div></div>')


def imagem(src, alt, w=1400, h=588):
    """Imagem sozinha, centralizada."""
    return (f'<img src="{src}" alt="{alt}" style="width:{w}px; height:{h}px; object-fit:contain; background:#FFFFFF; '
            f'border:1px solid {LINE}; border-radius:12px; align-self:center">')


# ---- deck ----
class Deck:
    """Monta os slides e grava <raiz>/project/{deck.json, slides/*.html}.

    Orçamento vertical de um slide de conteúdo: 792 px abaixo da margem superior.
    Cabeçalho (eyebrow + título de 1 linha) ≈ 176 px; título de 2 linhas ≈ 246 px.
    Título: ~35 caracteres por linha a 64 px.
    """

    def __init__(self, titulo, rodape, raiz="deck"):
        self.titulo, self.rodape = titulo, rodape
        self.raiz = os.path.join(os.path.abspath(raiz), "project")
        self.slides = []
        self.nao_conta = set()          # ids fora da contagem "n / N" (ex.: capa alternativa)

    def _add(self, sid, html):
        assert sid not in [s for s, _ in self.slides], f"id repetido: {sid}"
        self.slides.append((sid, html))

    def _rodape(self):
        return (f'<p style="position:absolute; left:128px; bottom:64px; width:1200px; font-size:24px; color:{MUTED}">{self.rodape}</p>'
                f'<p style="position:absolute; right:128px; bottom:64px; width:200px; text-align:right; font-size:24px; color:{MUTED}">{_PAG}</p>')

    def capa(self, eyebrow, titulo, subtitulo, autor, instituicao, nota="", sid="capa"):
        self._add(sid, f'''<section id="{sid}" data-transition="fade" style="background:{DARK}; color:{LIGHT}; font-family:{SANS}; padding:128px; display:flex; flex-direction:column; justify-content:space-between">
<p style="font-size:28px; font-weight:600; letter-spacing:3px; color:{ACCL}; text-transform:uppercase">{eyebrow}</p>
<div style="display:flex; flex-direction:column; gap:32px">
<h1 style="font-family:{SERIF}; font-size:104px; font-weight:600; line-height:1.05; color:{LIGHT}; width:1600px">{titulo}</h1>
<p style="{JUST}font-size:40px; line-height:1.35; color:{LIGHTBODY}; width:1500px">{subtitulo}</p>
</div>
<div style="display:flex; flex-direction:column; gap:10px">
<p style="font-size:32px; font-weight:600; color:{LIGHT}">{autor}</p>
<p style="font-size:26px; color:{LIGHTBODY}">{instituicao}</p>
</div>
<aside>{nota}</aside>
</section>
''')

    def conteudo(self, sid, eyebrow, titulo, *corpo, nota="", complemento=False):
        corpo = "".join(corpo)          # aceita vários blocos: conteudo(..., row(...), para(...), nota=...)
        selo = (f'<p style="position:absolute; right:128px; top:112px; width:300px; text-align:center; font-size:24px; font-weight:600; '
                f'color:{BLUE}; background:#E6EDF4; padding:8px 16px; border-radius:999px">complemento</p>') if complemento else ""
        self._add(sid, f'<section id="{sid}" data-transition="fade" style="background:{BG}; color:{DARK}; font-family:{SANS}; '
                       f'padding:128px 128px 160px; display:flex; flex-direction:column; gap:36px">\n'
                       f'<p style="font-size:24px; font-weight:600; letter-spacing:3px; color:{ACC}; text-transform:uppercase">{eyebrow}</p>\n'
                       f'<h2 style="font-family:{SERIF}; font-size:64px; font-weight:600; line-height:1.1; color:{DARK}; width:1350px">{titulo}</h2>\n'
                       f'{corpo}\n{selo}{self._rodape()}\n<aside>{nota}</aside>\n</section>\n')

    def divisoria(self, sid, parte, titulo, sub, nota=""):
        self._add(sid, f'<section id="{sid}" data-transition="push" style="background:{DARK}; color:{LIGHT}; font-family:{SANS}; padding:128px; '
                       f'display:flex; flex-direction:column; justify-content:center; gap:32px">\n'
                       f'<p style="font-family:{SERIF}; font-size:160px; font-weight:600; line-height:1; color:{ACCL}">{parte}</p>\n'
                       f'<h1 style="font-family:{SERIF}; font-size:88px; font-weight:600; line-height:1.1; color:{LIGHT}; width:1500px">{titulo}</h1>\n'
                       f'<p style="{JUST}font-size:36px; line-height:1.4; color:{LIGHTBODY}; width:1400px">{sub}</p>\n'
                       f'<aside>{nota}</aside>\n</section>\n')

    def destaque(self, sid, eyebrow, texto, sub, nota="", escuro=False):
        """Slide-frase em fundo laranja (ou azul-marinho com escuro=True)."""
        bg, fg, sfg = (DARK, LIGHT, LIGHTBODY) if escuro else (ACC, "#FBF7F0", "#F3DDCF")
        self._add(sid, f'<section id="{sid}" data-transition="fade" style="background:{bg}; color:{fg}; font-family:{SANS}; padding:128px; '
                       f'display:flex; flex-direction:column; justify-content:center; gap:40px">\n'
                       f'<p style="font-size:28px; font-weight:600; letter-spacing:3px; color:{sfg}; text-transform:uppercase">{eyebrow}</p>\n'
                       f'<h1 style="font-family:{SERIF}; font-size:80px; font-weight:600; line-height:1.15; color:{fg}; width:1600px">{texto}</h1>\n'
                       f'<p style="{JUST}font-size:36px; line-height:1.4; color:{sfg}; width:1500px">{sub}</p>\n'
                       f'<aside>{nota}</aside>\n</section>\n')

    def salva(self, secoes=None):
        """secoes = {"s1": ("descrição", "id_inicial"), ...}. Grava arquivos e devolve o mapa `files` para publicar."""
        os.makedirs(os.path.join(self.raiz, "slides"), exist_ok=True)
        ordem = []
        contados = [sid for sid, _ in self.slides if sid not in self.nao_conta]
        N, n = len(contados), 0
        for sid, html in self.slides:
            if sid not in self.nao_conta:
                n += 1
            ordem.append(sid)
            with open(os.path.join(self.raiz, "slides", f"{sid}.html"), "w", encoding="utf-8") as f:
                f.write(html.replace(_PAG, f"{n} / {N}"))
        secoes = secoes or {"s1": (self.titulo, ordem[0])}
        agora = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        idx = os.path.join(self.raiz, "deck.json")
        criado = {"v": 1, "at": agora}
        if os.path.exists(idx):                      # preserva createdOnFiles de um deck já criado
            criado = json.load(open(idx, encoding="utf-8")).get("createdOnFiles", criado)
        deck = {"v": 4, "createdOnFiles": criado, "title": self.titulo, "order": ordem,
                "sections": {k: {"description": d, "start": s} for k, (d, s) in secoes.items()},
                "cover": ordem[0], "faces": FACES, "designSystems": []}
        with open(idx, "w", encoding="utf-8") as f:
            json.dump(deck, f, ensure_ascii=False, indent=1)
        files = {f"project/slides/{s}.html": f"project/slides/{s}.html" for s in ordem}
        with open(os.path.join(os.path.dirname(self.raiz), "files_map.json"), "w", encoding="utf-8") as f:
            json.dump(files, f, ensure_ascii=False)
        print(f"{N} slides gravados em {self.raiz} (mapa de publicação: files_map.json)")
        return files


# ---- figuras (matplotlib) no mesmo estilo ----
FIG = {"azul": BLUE, "laranja": "#C4622D", "escuro": DARK, "cinza": "0.45", "verde": "#6B8E4E"}


def estilo_figuras():
    """Times + STIX, fundo transparente. Use virgula(ax) para vírgula decimal e sinal de menos."""
    import matplotlib
    matplotlib.rcParams.update({
        "pdf.fonttype": 42, "savefig.transparent": True, "font.family": "serif",
        "font.serif": ["Times New Roman", "Times", "STIXGeneral", "DejaVu Serif"],
        "mathtext.fontset": "stix", "axes.edgecolor": "black", "axes.linewidth": 1.0,
        "legend.frameon": True, "legend.edgecolor": "black", "legend.framealpha": 1.0, "font.size": 13})


def virgula(ax, x=True, y=True):
    import matplotlib.ticker as mt
    f = mt.FuncFormatter(lambda v, p: f"{v:g}".replace(".", ",").replace("-", "−"))
    if x: ax.xaxis.set_major_formatter(f)
    if y: ax.yaxis.set_major_formatter(f)
