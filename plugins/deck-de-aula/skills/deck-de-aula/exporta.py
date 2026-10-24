#!/usr/bin/env python3
# ===========================================================================
# exporta.py — copia o kit da skill deck-de-aula para a pasta de uma aula.
# Uso: python3 <pasta-da-skill>/exporta.py <pasta-da-aula> [--exemplos] [--atualizar] [--trabalho]
#   → <aula>/deck/ com o kit; <aula>/literatura/ e <aula>/MD/ criadas se faltarem.
#   --trabalho (deck de um trabalho acadêmico próprio): kit em <pasta>/Deck/,
#   com Deck/figuras/ e Deck/fontes/; não cria literatura/ nem MD/ (o trabalho já tem a pasta de referências).
#   Arquivos de conteúdo (gera_aula.py, gera_figuras.py, equacoes/equacoes.py) nunca são sobrescritos.
#   Bibliotecas (deck_estilo, blocos, figuras_base, desenho, checa_deck, animacao, quadro_anim, mede_slides,
#   gera_equacoes_svg) só com --atualizar. figuras/anim_exemplo.html (molde de animação) entra uma vez.
#   --exemplos copia também exemplos/ (anatomia da pelve, modelos de radioterapia).
# ===========================================================================
import os, shutil, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.join(AQUI, "kit")
args = [a for a in sys.argv[1:] if not a.startswith("--")]
if not args:
    sys.exit("uso: exporta.py <pasta-da-aula> [--exemplos] [--atualizar] [--trabalho]")
aula = os.path.abspath(os.path.expanduser(args[0]))
if not os.path.isdir(aula):
    sys.exit(f"pasta da aula não existe: {aula}")
if "--trabalho" in sys.argv:
    deck = os.path.join(aula, "Deck")
    pastas = (deck, os.path.join(deck, "equacoes"), os.path.join(deck, "figuras"), os.path.join(deck, "fontes"))
else:
    deck = os.path.join(aula, "deck")
    pastas = (deck, os.path.join(deck, "equacoes"), os.path.join(deck, "figuras"), os.path.join(aula, "literatura"),
              os.path.join(aula, "MD"))
for p in pastas:
    os.makedirs(p, exist_ok=True)

CONTEUDO = {"gera_aula.py", "gera_figuras.py", os.path.join("equacoes", "equacoes.py")}
LIBS = ["deck_estilo.py", "blocos.py", "figuras_base.py", "desenho.py", "checa_deck.py", "animacao.py", "quadro_anim.py",
        "mede_slides.py", os.path.join("equacoes", "gera_equacoes_svg.py")]


def copia(rel, origem=KIT):
    src, dst = os.path.join(origem, rel), os.path.join(deck, rel)
    if os.path.exists(dst) and (rel in CONTEUDO or "--atualizar" not in sys.argv):
        print("mantido:", rel); return
    shutil.copy2(src, dst); print("copiado:", rel)


for rel in LIBS + sorted(CONTEUDO):
    copia(rel)
exemplo = os.path.join(deck, "figuras", "anim_exemplo.html")        # molde preenchido de animação; nunca sobrescrito
if not os.path.exists(exemplo):
    shutil.copy2(os.path.join(KIT, "anim_exemplo.html"), exemplo); print("copiado: figuras/anim_exemplo.html")
if "--exemplos" in sys.argv:
    for f in sorted(os.listdir(os.path.join(AQUI, "exemplos"))):
        if f.endswith(".py"):
            copia(f, os.path.join(AQUI, "exemplos"))
readme = os.path.join(deck, "README.md")
if not os.path.exists(readme):
    open(readme, "w", encoding="utf-8").write(
        "# Deck da aula (skill deck-de-aula)\n\n"
        "1. `python3 gera_figuras.py` → figuras/*.png\n"
        "2. `python3 equacoes/gera_equacoes_svg.py` → equacoes/svg/*.svg (lista em equacoes/equacoes.py)\n"
        "3. Subir figuras como assets do artifact e gravar `blobs.json` = {nome: \"/_blob/<id>\"}\n"
        "4. `python3 gera_aula.py` → aula/project/ (deck.json + slides/)\n"
        "5. `python3 checa_deck.py aula --blobs blobs.json` → aula/publicar.json (mapa `files` do publish)\n"
        "6. Animações: `python3 quadro_anim.py figuras/anim_<nome>.html /tmp/q 2 8` (olhar os quadros) e\n"
        "   `python3 mede_slides.py aula` (título em 1 linha, fundo ≤ 920, x-embed alinhado e igual à fonte)\n")
print(f"kit em {deck}")
