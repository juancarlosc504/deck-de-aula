#!/usr/bin/env python3
# ===========================================================================
# desenho.py — esquemas desenhados "bonitos" para qualquer tema (skill deck-de-aula).
# Serve para anatomia, equipamentos, sistemas, mapas conceituais com formas orgânicas etc.
#
#   fechada(pts)            contorno fechado suave (spline periódica pelos pontos de controle)
#   tubo(centro, larg)      estrutura tubular por linha central + larguras (vaso, intestino, cabo, fibra…)
#   pera(base, topo, perfil) forma alongada por perfil de meias-larguras (órgão, frasco, gota…)
#   preenche(ax, xy, cor)   preenche com (fundo, contorno) + realce interno suave que dá volume sem gradiente
#   rotulo(ax, txt, alvo, pos) rótulo fora do desenho com linha fina até um ponto dentro da estrutura
# Paleta PAL: tecidos (osso, pele, gordura, músculo, órgãos…) e tons neutros do deck (papel, metal, vidro, água).
#
# Lições: POUCOS pontos de controle → contorno arredondado (muitos nós = cantos); desenhe do fundo para a frente
# (zorder); rótulos fora do desenho; sempre ax.set_aspect("equal"); diga na nota do slide se está fora de escala.
# Exemplo completo de anatomia em ../exemplos/anatomia_pelve.py.
# ===========================================================================
import numpy as np
from scipy.interpolate import splprep, splev

TXT = "#2B3440"
PAL = {  # (preenchimento, contorno)
    "osso": ("#ECE5D5", "#9C907A"), "pele": ("#F6DCCB", "#B07A5E"), "gordura": ("#FBF1D9", "#C9AE6E"),
    "musculo": ("#E9B9AC", "#9A4A40"), "orgao": ("#F3CEC3", "#AE5E54"), "orgao2": ("#E8A898", "#9A4A40"),
    "bexiga": ("#F5E7B9", "#B38E25"), "intestino": ("#E4CDB5", "#86664B"), "pulmao": ("#E3ECF3", "#7F97AD"),
    "vaso": ("#E8C35A", "#B38E25"), "tecido_mole": ("#F3EADF", "#C8B69F"),
    "papel": ("#FCFAF5", "#DDD5C5"), "metal": ("#D9DEE5", "#1C2A3A"), "vidro": ("#EEF2F6", "#8A98A8"),
    "agua": ("#DCE8F2", "#2F5D8A"), "destaque": ("#F7E7D8", "#A34A1C"),
}


def fechada(pts, n=500):
    p = np.asarray(pts, float)
    p = np.vstack([p, p[:1]])
    tck, _ = splprep([p[:, 0], p[:, 1]], s=0, per=True)
    return np.array(splev(np.linspace(0, 1, n), tck)).T


def tubo(centro, larg, n=400):
    """Polígono de um tubo ao longo da linha central; larg = valor ou lista de larguras. Devolve (contorno, linha_central)."""
    c = np.asarray(centro, float)
    tck, _ = splprep([c[:, 0], c[:, 1]], s=0, k=min(3, len(c) - 1))
    u = np.linspace(0, 1, n)
    x, y = splev(u, tck); dx, dy = splev(u, tck, der=1)
    L = np.hypot(dx, dy); nx, ny = -dy / L, dx / L
    w = np.interp(u, np.linspace(0, 1, len(larg)), larg) / 2 if np.ndim(larg) else np.full(n, larg / 2)
    esq = np.c_[x + nx * w, y + ny * w]; dir_ = np.c_[x - nx * w, y - ny * w][::-1]
    return np.vstack([esq, dir_]), np.c_[x, y]


def pera(base, topo, perfil):
    """Forma alongada ao longo do eixo base→topo; perfil = [(t, meia-largura)], t de 0 (base) a 1 (topo).
    Só os nós do perfil viram pontos de controle: a spline periódica arredonda o contorno."""
    a, b = np.asarray(base, float), np.asarray(topo, float)
    u = (b - a) / np.linalg.norm(b - a); nv = np.array([-u[1], u[0]]); L = np.linalg.norm(b - a)
    lado1 = [a + u * L * t + nv * w for t, w in perfil]
    lado2 = [a + u * L * t - nv * w for t, w in perfil][::-1]
    return fechada(np.array(lado1 + [b + u * 0.07 * L] + lado2 + [a - u * 0.03 * L]))


def preenche(ax, xy, cor, lw=1.8, z=2, alpha=1.0, brilho=True):
    """cor = nome em PAL ou (preenchimento, contorno)."""
    fc, ec = PAL[cor] if isinstance(cor, str) else cor
    ax.fill(xy[:, 0], xy[:, 1], fc=fc, ec=ec, lw=lw, zorder=z, alpha=alpha)
    if brilho:
        c = xy.mean(axis=0); s = c + 0.78 * (xy - c) + np.array([-0.04, 0.06]) * np.ptp(xy, axis=0)
        ax.fill(s[:, 0], s[:, 1], fc="white", ec="none", alpha=0.22 * alpha, zorder=z + 0.1)


def rotulo(ax, texto, alvo, pos, ha="left", cor=TXT, tam=17):
    ax.annotate(texto, xy=alvo, xytext=pos, fontsize=tam, color=cor, ha=ha, va="center", zorder=20,
                arrowprops=dict(arrowstyle="-", color="0.4", lw=1.1, shrinkA=3, shrinkB=0))
    ax.plot(*alvo, "o", ms=4, color="0.3", zorder=21)
