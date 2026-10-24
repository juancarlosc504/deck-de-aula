# equacoes.py — lista de equações da aula para gera_equacoes_svg.py.
# nome: ("g" = equação principal em eqbox, corpo 44 px | "m" = coluna lateral, corpo 34 px, LaTeX em modo display
#        | "s" = símbolo em linha no texto, 32 px | "t" = símbolo em linha no título, 64 px [, corpo_px opcional])
EQ = {
    "inverso": ("m", r"D(r)\propto\frac{1}{r^{2}}"),
    "eqd2":    ("m", r"\mathrm{EQD2}=D\,\frac{d+\alpha/\beta}{2~\mathrm{Gy}+\alpha/\beta}"),
    "tg43":    ("g", r"\dot D(r,\theta)=S_K\,\Lambda\,\frac{G_L(r,\theta)}{G_L(r_0,\theta_0)}\,g_L(r)\,F(r,\theta)"),
    "geomL":   ("m", r"G_L(r,\theta)=\begin{cases}\dfrac{\beta}{L\,r\,\sin\theta}, & \theta\neq 0^\circ,\ 180^\circ\\[10pt]"
                     r"\dfrac{1}{r^{2}-L^{2}/4}, & \theta=0^\circ\ \text{ou}\ 180^\circ\end{cases}"),
    "s_sk":    ("s", r"S_K"),
    "s_glr":   ("s", r"g_L(r)"),
    "t_gl":    ("t", r"G_L"),
}
