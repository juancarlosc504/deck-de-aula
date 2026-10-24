#!/usr/bin/env python3
# ===========================================================================
# gera_figuras.py — MODELO de gerador de figuras da aula (skill deck-de-aula).
# Rode: python3 gera_figuras.py → figuras/*.png (fundo transparente, Times, vírgula decimal)
# Regras: um gerador .py por conjunto de figuras; dados publicados ou modelo/conta explícita (diga qual na nota);
# figuras de modelo são ILUSTRATIVAS; nada de material não publicado (ex.: tese em andamento), salvo no deck do
# próprio trabalho para banca ou orientador.
# Depois: subir figuras/ como assets do artifact e gravar blobs.json = {nome: "/_blob/<id>"}.
# ===========================================================================
import numpy as np
import matplotlib.pyplot as plt
from figuras_base import salva, limpa, virgula, numero_br, BLUE, ACC, DARK, LAR, VERDE
from desenho import fechada, tubo, pera, preenche, rotulo


def fig_exemplo():
    """Gráfico simples: curva com pontos anotados (troque pelo conteúdo da aula)."""
    r = np.linspace(0.5, 5, 300)
    fig, ax = plt.subplots(figsize=(8.5, 5.6))
    ax.plot(r, 100 / r ** 2, color=BLUE, lw=3, label="$D \\propto 1/r^2$")
    for rr, c in ((1, DARK), (2, LAR), (3, VERDE)):
        v = 100 / rr ** 2
        ax.plot(rr, v, "o", ms=12, color=c, mec="white", mew=2, zorder=5)
        ax.annotate(numero_br(v, 0) + " %", (rr, v), xytext=(14, 10), textcoords="offset points", fontsize=18, color=c)
    ax.set_xlabel("distância (cm)"); ax.set_ylabel("valor relativo (%)")
    limpa(ax); virgula(ax); ax.legend(fontsize=15)
    salva(fig, "fig_exemplo")


def esq_exemplo():
    """Esquema desenhado com o desenho.py: uma forma orgânica, um tubo e rótulos com linha de chamada."""
    fig, ax = plt.subplots(figsize=(9, 6))
    preenche(ax, fechada([(0, 0), (2.5, -0.4), (4, 1.2), (3.2, 3.4), (0.8, 3.6), (-0.6, 1.8)]), "orgao", z=2)
    preenche(ax, tubo([(-3, 1.5), (-1.5, 2.2), (0, 1.8)], [0.8, 0.6, 0.5])[0], "vaso", z=1)
    preenche(ax, pera((5.5, 0), (5.5, 3.5), [(0, 0.6), (0.5, 1.0), (0.9, 0.7)]), "vidro", z=2)
    rotulo(ax, "estrutura A", (2.0, 1.6), (7.5, 3.4)); rotulo(ax, "tubo", (-2.0, 2.0), (-4.5, 3.6), ha="right")
    rotulo(ax, "forma em pera", (5.5, 1.8), (7.5, 1.0))
    ax.set_xlim(-6, 10); ax.set_ylim(-1, 4.5); ax.set_aspect("equal"); ax.axis("off")
    salva(fig, "esq_exemplo")


if __name__ == "__main__":
    fig_exemplo(); esq_exemplo()
