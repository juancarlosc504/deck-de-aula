#!/usr/bin/env python3
# ===========================================================================
# anatomia_pelve.py — EXEMPLO de anatomia esquemática com o desenho.py do kit (skill deck-de-aula).
# Copie para o projeto com: exporta.py <projeto> --exemplos   (precisa de desenho.py e figuras_base.py no mesmo lugar)
#
# Ferramentas vêm do desenho.py; aqui só a paleta T dos tecidos pélvicos e os desenhos.
#
# Exemplos prontos (desenham num eixo; ajuste coordenadas para outros casos):
#   pelve_feminina_sagital(ax)      — sacro, sínfise, útero, colo, vagina, bexiga, reto, sigmoide, tandem + anel
#   pelve_feminina_coronal(ax)      — ilíacos, paramétrios, ureteres, útero/colo/vagina, GTV/CTV-HR/CTV-IR, ponto A
#   utero_coronal(ax, esc, dz, a)   — só a silhueta (útil como fundo de mapas de isodose)
#   prostata_transversal(ax)        — sínfise, próstata, uretra, reto com luz, gabarito e agulhas
# Rode `python3 anatomia_pelve.py` para gerar figuras/anat_*.png de demonstração.
#
# Lições: poucos pontos de controle dão contornos arredondados (muitos nós = cantos); desenhe primeiro os fundos
# (osso, tubos) e por cima os órgãos; rótulos fora do desenho, com linha fina até um ponto dentro da estrutura.
# Desenhos fora de escala exata: diga isso na nota do slide.
# ===========================================================================
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, Circle
from matplotlib.path import Path
from figuras_base import salva, LAR, VERM, DARK, ACC
from modelos_rt import dose_pts

TXT = "#2B3440"
T = {"osso": ("#ECE5D5", "#9C907A"), "bexiga": ("#F5E7B9", "#B38E25"), "utero": ("#F3CEC3", "#AE5E54"),
     "colo": ("#E8A898", "#9A4A40"), "vagina": ("#F8DCD4", "#AE5E54"), "reto": ("#E4CDB5", "#86664B"),
     "param": ("#F3EADF", "#C8B69F"), "prostata": ("#F0CBB6", "#A0583F"), "uretra": ("#FBEFC6", "#B38E25"),
     "pulmao": ("#E3ECF3", "#7F97AD"), "pele": ("#F6DCCB", "#B07A5E"), "gordura": ("#FBF1D9", "#C9AE6E")}


# ---------------------------------------------------------------- ferramentas (do kit)
from desenho import fechada, tubo, pera, rotulo
from desenho import preenche as _preenche


def orgao(ax, xy, tecido, **k):
    _preenche(ax, xy, T[tecido] if isinstance(tecido, str) else tecido, **k)


# ---------------------------------------------------------------- exemplos
def pelve_feminina_sagital(ax, tandem=True, rotulos=True):
    """Corte sagital esquemático da pelve feminina (anterior à direita), em cm aproximados."""
    sacro, cs = tubo([(-4.3, 10.8), (-5.4, 8.4), (-5.8, 5.8), (-5.4, 3.3), (-4.5, 1.4), (-3.5, 0.2)], [2.6, 2.5, 2.2, 1.5, 0.9, 0.5])
    orgao(ax, sacro, "osso", z=1)
    for yy in np.linspace(9.6, 2.6, 5):
        k = np.argmin(abs(cs[:, 1] - yy)); cx, cy = cs[k]
        ax.plot([cx - 0.9, cx + 0.9], [cy + 0.25, cy - 0.25], color=T["osso"][1], lw=1, alpha=0.6, zorder=1.5)
    orgao(ax, fechada([(2.9, -0.5), (3.6, -0.1), (4.0, 1.1), (3.8, 2.4), (3.2, 2.7), (2.8, 1.8), (2.6, 0.5)]), "osso", z=1)
    orgao(ax, tubo([(-1.55, 3.0), (-1.45, 1.8), (-0.95, 0.3), (-0.3, -1.3), (0.3, -2.7)], [1.5, 1.15, 1.0, 0.95, 0.9])[0], "vagina", z=2)
    orgao(ax, tubo([(-1.3, -2.9), (-2.0, -1.2), (-2.8, 0.8), (-3.3, 3.0), (-3.45, 5.0), (-3.15, 6.7), (-2.4, 8.2),
                    (-1.2, 9.1), (0.1, 9.5), (1.0, 10.4)], [1.1, 1.5, 1.75, 1.6, 1.45, 1.3, 1.15, 1.1, 1.05, 1.0])[0], "reto", z=2)
    orgao(ax, fechada([(0.2, 1.3), (1.5, 0.9), (2.4, 1.6), (2.6, 3.0), (2.2, 4.3), (1.1, 4.9), (-0.1, 4.5), (-0.5, 3.3), (-0.4, 2.0)]), "bexiga", z=3)
    OS, FUNDO = np.array([-1.55, 2.75]), np.array([1.35, 7.9])
    orgao(ax, pera(OS, FUNDO, [(0, 0.72), (0.2, 0.85), (0.33, 0.78), (0.55, 1.45), (0.8, 1.75), (0.97, 1.05)]), "utero", z=4)
    orgao(ax, pera(OS, OS + 0.3 * (FUNDO - OS), [(0, 0.72), (0.6, 0.86), (0.95, 0.8)]), "colo", z=4.5, brilho=False)
    u = (FUNDO - OS) / np.linalg.norm(FUNDO - OS); nv = np.array([-u[1], u[0]])
    cav = np.array([OS + u * s for s in np.linspace(0.4, 4.9, 30)])
    ax.plot(cav[:, 0], cav[:, 1], color=T["utero"][1], lw=1.2, ls=(0, (3, 2)), zorder=5)
    if tandem:
        tip, base = OS + u * 4.6, OS - u * 0.35
        ax.plot([base[0], tip[0]], [base[1], tip[1]], color=DARK, lw=5, solid_capstyle="round", zorder=8)
        for s in (-1, 1):
            ax.add_patch(Circle(OS - u * 0.25 + s * nv * 0.95, 0.24, fc="#5C6B7A", ec=DARK, lw=1.5, zorder=8))
    if rotulos:
        rotulo(ax, "útero", (2.2, 6.2), (4.7, 7.3)); rotulo(ax, "bexiga", (1.6, 3.4), (4.7, 4.6))
        rotulo(ax, "sínfise púbica", (3.4, 1.0), (4.7, 1.2)); rotulo(ax, "vagina", (-0.4, -1.0), (4.7, -1.6))
        rotulo(ax, "sigmoide", (-1.2, 9.1), (-7.0, 10.6), ha="right"); rotulo(ax, "sacro", (-5.6, 6.5), (-7.0, 8.3), ha="right")
        rotulo(ax, "reto", (-3.1, 2.0), (-7.0, 4.2), ha="right"); rotulo(ax, "colo", tuple(OS + u * 0.9), (-7.0, 2.2), ha="right")
        if tandem:
            rotulo(ax, "tandem", tuple(OS + u * 4.3), (4.7, 9.4))
            rotulo(ax, "anel (em corte)", tuple(OS - u * 0.25 - nv * 0.95), (-7.0, -1.2), ha="right")
        ax.text(5.9, -2.9, "anterior →", fontsize=14, color="0.45", ha="right")
    ax.set_xlim(-10.5, 8.2); ax.set_ylim(-3.2, 11.3); ax.set_aspect("equal"); ax.axis("off")


def utero_coronal(ax, esc=1.0, dz=0.0, alpha=1.0):
    """Silhueta coronal de útero, colo e vagina (eixo vertical em x = 0). Devolve (os, fundo)."""
    OS, FU = np.array([0, 0.6 * esc + dz]), np.array([0, 8.2 * esc + dz])
    orgao(ax, tubo([(0, 1.3 * esc + dz), (0, -0.8 * esc + dz), (0, -3.2 * esc + dz)], [3.6 * esc, 2.8 * esc, 2.4 * esc])[0], "vagina", z=2, alpha=alpha)
    orgao(ax, pera(OS, FU, [(0, 1.3 * esc), (0.28, 1.42 * esc), (0.4, 1.28 * esc), (0.66, 2.35 * esc), (0.9, 2.1 * esc)]), "utero", z=3, alpha=alpha)
    orgao(ax, pera(OS, OS + 0.34 * (FU - OS), [(0, 1.3 * esc), (0.6, 1.42 * esc), (0.95, 1.3 * esc)]), "colo", z=3.5, alpha=alpha, brilho=False)
    return OS, FU


def pelve_feminina_coronal(ax, volumes=True, rotulos=True):
    """Corte coronal com ilíacos, paramétrios, ureteres, útero/colo/vagina; volumes do ICRU 89 e ponto A opcionais."""
    for s in (-1, 1):
        orgao(ax, fechada([(s * 5.3, 9.6), (s * 7.3, 8.9), (s * 7.8, 6.0), (s * 6.9, 3.2), (s * 6.0, 0.9), (s * 5.4, -1.2),
                           (s * 4.6, -1.3), (s * 4.8, 1.1), (s * 5.2, 3.6), (s * 5.0, 6.5)]), "osso", z=1)
        orgao(ax, fechada([(s * 1.3, 3.9), (s * 3.2, 4.3), (s * 4.9, 3.7), (s * 5.0, 1.9), (s * 4.5, 0.6), (s * 2.8, 0.7), (s * 1.3, 1.0)]),
              "param", z=1.5, brilho=False)
        ur = tubo([(s * 3.8, 9.8), (s * 3.2, 6.6), (s * 2.4, 3.6), (s * 1.6, 1.4), (s * 1.0, -0.2)], 0.28)[0]
        ax.fill(ur[:, 0], ur[:, 1], fc="#E8C35A", ec="#B38E25", lw=1, zorder=1.8)
    utero_coronal(ax)
    if volumes:
        gtvi = fechada([(-3.6, 2.4), (-2.4, 3.95), (0.3, 4.2), (1.9, 3.3), (2.0, 1.4), (0.9, 0.45), (-1.3, 0.45), (-3.2, 1.2)])
        ctvhr = fechada([(-2.2, 2.3), (-1.7, 3.8), (0, 4.1), (1.5, 3.7), (1.6, 1.6), (0.9, 0.55), (-1.0, 0.55), (-2.0, 1.2)])
        ctvir = fechada([(-4.5, 2.4), (-3.4, 5.0), (0, 5.3), (2.8, 4.7), (2.9, 1.3), (1.7, -0.5), (-1.7, -0.5), (-4.1, 0.6)])
        gtvr = fechada([(-1.8, 2.0), (-1.2, 2.9), (-0.5, 2.5), (-0.7, 1.5), (-1.4, 1.35)])
        ax.fill(ctvir[:, 0], ctvir[:, 1], fc=ACC, alpha=0.06, zorder=5); ax.plot(ctvir[:, 0], ctvir[:, 1], color=ACC, lw=2.6, zorder=6)
        ax.plot(gtvi[:, 0], gtvi[:, 1], color=DARK, lw=2.0, ls=(0, (4, 3)), zorder=6)
        ax.fill(ctvhr[:, 0], ctvhr[:, 1], fc=VERM, alpha=0.12, zorder=6); ax.plot(ctvhr[:, 0], ctvhr[:, 1], color=VERM, lw=3, zorder=7)
        ax.fill(gtvr[:, 0], gtvr[:, 1], fc=VERM, ec="#5E1010", lw=1.5, alpha=0.9, zorder=7)
    ax.plot([0, 0], [0.25, 6.8], color=DARK, lw=6, solid_capstyle="round", zorder=9)
    ax.add_patch(Ellipse((0, 0.3), 3.1, 0.75, fc="none", ec=DARK, lw=4, zorder=9))
    for s in (-1, 1):
        ax.plot(s * 2.0, 2.6, marker="*", ms=17, color=DARK, mec="white", mew=1.2, zorder=10)
    ax.text(2.25, 2.95, "A", fontsize=17, fontweight="bold", color=DARK, zorder=10)
    if rotulos:
        rotulo(ax, "paramétrio", (3.9, 3.2), (8.6, 5.2)); rotulo(ax, "ureter", (3.25, 6.8), (8.6, 7.3))
        rotulo(ax, "anel", (1.5, 0.2), (8.6, -0.6)); rotulo(ax, "vagina", (1.0, -2.6), (8.6, -2.4))
        rotulo(ax, "útero", (-1.6, 6.9), (-8.6, 8.2), ha="right"); rotulo(ax, "tandem", (0, 6.0), (-8.6, 6.4), ha="right")
        rotulo(ax, "osso ilíaco", (-6.6, 4.0), (-8.6, 0.0), ha="right")
        if volumes:
            rotulo(ax, "CTV-HR", (1.55, 2.6), (8.6, 3.3), cor=VERM); rotulo(ax, "CTV-IR", (2.85, 1.8), (8.6, 1.4), cor=ACC)
            rotulo(ax, "GTV-Tinit (diagnóstico)", (-3.3, 1.9), (-8.6, 4.2), ha="right")
            rotulo(ax, "GTV-Tres", (-1.2, 2.2), (-8.6, 2.0), ha="right")
    ax.set_xlim(-14.5, 14.5); ax.set_ylim(-3.6, 10.2); ax.set_aspect("equal"); ax.axis("off")


def prostata_transversal(ax, agulhas=True, isodoses=True, rotulos=True):
    """Corte transverso da próstata (anterior para cima); agulhas no gabarito e isodoses 1/r² (ILUSTRATIVO)."""
    pro = fechada([(-2.2, 0.5), (-1.95, 1.75), (-1.0, 2.6), (1.0, 2.6), (1.95, 1.75), (2.2, 0.5), (1.5, -0.55), (0, -0.85), (-1.5, -0.55)])
    orgao(ax, fechada([(-2.8, 3.8), (-1.2, 4.25), (0, 4.0), (1.2, 4.25), (2.8, 3.8), (2.6, 4.9), (0, 5.3), (-2.6, 4.9)]), "osso", z=1)
    orgao(ax, fechada([(-2.0, -2.3), (-1.6, -1.45), (0, -1.15), (1.6, -1.45), (2.0, -2.3), (1.5, -3.2), (0, -3.45), (-1.5, -3.2)]), "reto", z=1)
    luz = fechada([(-1.0, -2.3), (0, -2.0), (1.0, -2.3), (0, -2.65)])
    ax.fill(luz[:, 0], luz[:, 1], fc="#C9AE92", ec="#86664B", lw=1, zorder=1.5)
    orgao(ax, pro, "prostata", z=2)
    ax.add_patch(Circle((0, 1.3), 0.3, fc=T["uretra"][0], ec=T["uretra"][1], lw=1.6, zorder=3))
    ag = []
    if agulhas:
        P = Path(pro)
        cand = [(x, y) for x in np.arange(-2.0, 2.01, 1.0) for y in np.arange(-0.5, 2.51, 1.0)]
        cand += [(x, y) for x in np.arange(-1.5, 1.51, 1.0) for y in (0.0, 2.0)]
        ag = [(x, y) for x, y in cand if P.contains_point((x, y)) and np.min(np.hypot(pro[:, 0] - x, pro[:, 1] - y)) > 0.3
              and np.hypot(x, y - 1.3) > 0.85]
        gx, gy = np.meshgrid(np.arange(-3.0, 3.01, 0.5), np.arange(-0.5, 3.51, 0.5))
        ax.plot(gx, gy, ".", color="0.72", ms=3, zorder=2.5)
        if isodoses:
            F = np.array([(x, y, z) for x, y in ag for z in np.arange(-1.5, 1.51, 0.5)]); w = np.ones(len(F))
            X, Y = np.meshgrid(np.linspace(-3.8, 3.8, 381), np.linspace(-3.6, 5.6, 461))
            ref = np.percentile(dose_pts(F, w, pro[::5, 0], pro[::5, 1], 0 * pro[::5, 0]), 10)
            cs = ax.contour(X, Y, dose_pts(F, w, X, Y, 0 * X) / ref, levels=[1.0, 1.5], colors=[LAR, VERM], linewidths=[2.6, 1.8], zorder=4)
            ax.clabel(cs, fmt={1.0: "100 %", 1.5: "150 %"}, fontsize=13)
        ax.plot([a[0] for a in ag], [a[1] for a in ag], "o", color=DARK, ms=9, mec="white", mew=1.2, zorder=5)
    if rotulos:
        rotulo(ax, "sínfise púbica", (1.8, 4.5), (4.4, 4.9)); rotulo(ax, "próstata", (1.9, 1.9), (4.4, 2.9))
        rotulo(ax, "uretra", (0.25, 1.4), (4.4, 1.3)); rotulo(ax, "reto", (1.7, -2.4), (4.4, -2.4))
        if ag:
            rotulo(ax, "agulha", tuple(ag[-1]), (4.4, -0.2))
            ax.text(-3.8, -0.95, "gabarito:\ngrade de 5 mm", fontsize=13, color="0.45", va="center")
    ax.set_xlim(-3.9, 7.4); ax.set_ylim(-3.8, 5.6); ax.set_aspect("equal"); ax.axis("off")


if __name__ == "__main__":
    for nome, f, tam in (("anat_pelve_sagital", pelve_feminina_sagital, (10.5, 9.0)),
                         ("anat_pelve_coronal", pelve_feminina_coronal, (13.5, 9.0)),
                         ("anat_prostata", prostata_transversal, (9.5, 10))):
        fig, ax = plt.subplots(figsize=tam); f(ax); salva(fig, nome)
