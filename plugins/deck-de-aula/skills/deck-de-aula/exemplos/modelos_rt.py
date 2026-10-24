#!/usr/bin/env python3
# ===========================================================================
# modelos_rt.py — modelos simples de radioterapia/braquiterapia para figuras ILUSTRATIVAS (exemplo da skill).
# dose_pts: fontes pontuais com 1/r², sem atenuação; dvh_param: D_x(cm³) e D_x(%); eqd2: LQ.
# Servem para forma e tendência, nunca para valores clínicos: diga isso na nota do slide.
# ===========================================================================
import numpy as np


def dose_pts(fontes, pesos, x, y, z, rmin=0.15):
    """Soma de fontes pontuais com 1/r² (cm); pesos ~ tempos de parada."""
    d = np.zeros(np.broadcast(x, y, z).shape)
    for (sx, sy, sz), w in zip(fontes, pesos):
        d = d + w / np.maximum((x - sx) ** 2 + (y - sy) ** 2 + (z - sz) ** 2, rmin ** 2)
    return d


def dvh_param(D, mascara, dv):
    """Devolve Dxcc(cc), Dpct(p) e o volume (cm³) de uma estrutura (máscara booleana) num grid de voxel dv (cm³)."""
    v = np.sort(D[mascara])[::-1]; n = len(v)
    return (lambda cc: v[max(int(round(cc / dv)), 1) - 1]), (lambda p: v[max(int(round(p / 100 * n)), 1) - 1]), n * dv


def eqd2(D, d, ab):
    """EQD2 = D (d + α/β)/(2 + α/β); D total e d por fração em Gy."""
    return D * (d + ab) / (2 + ab)
