#!/usr/bin/env python3
# ===========================================================================
# figuras_base.py — base de qualquer figura de aula (skill deck-de-aula).
# Estilo das figuras: Times + STIX, fundo transparente, vírgula decimal; salva() e limpa().
# Cores do deck: BLUE, ACC (laranja escuro), DARK (azul-marinho), LAR (laranja de figura), VERDE, VERM, CINZA.
# ===========================================================================
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from deck_estilo import estilo_figuras, virgula, FIG, BLUE, ACC, DARK

estilo_figuras()
plt.rcParams["font.size"] = 16
LAR, CINZA, VERDE, VERM = FIG["laranja"], "0.45", FIG["verde"], "#8B1A1A"
OUT = os.path.join(os.getcwd(), "figuras")


def salva(fig, nome, out=None):
    """Grava figuras/<nome>.png (200 dpi, fundo transparente).
    Use nomes distintos também em minúsculas: o disco do Mac não diferencia (x_G.png e x_g.png são o mesmo arquivo)."""
    out = out or OUT
    os.makedirs(out, exist_ok=True)
    fig.savefig(os.path.join(out, nome + ".png"), dpi=200, bbox_inches="tight")
    plt.close(fig)
    print("ok", nome)


def limpa(ax):
    """Tira as bordas de cima e da direita."""
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


def numero_br(v, casas=1):
    """Número com vírgula decimal e sinal de menos tipográfico, para rótulos e anotações."""
    return f"{v:.{casas}f}".replace(".", ",").replace("-", "−")
