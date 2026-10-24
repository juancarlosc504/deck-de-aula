#!/usr/bin/env python3
# ===========================================================================
# gera_aula.py — MODELO de gerador de aula (skill deck-de-aula). Copie, renomeie (ex.: gera_aula1.py) e preencha.
# Rode: python3 gera_aula.py → <SAIDA>/project (deck.json + slides/) e <SAIDA>/files_map.json
# Depois: python3 checa_deck.py <SAIDA> --blobs blobs.json   (gera <SAIDA>/publicar.json para o Artifact publish)
#
# Fontes desta aula: [listar aqui: esquema do autor, PDFs da pasta literatura/, documentos conferidos]
# Figuras: gera_figuras.py (ILUSTRATIVO = modelo/esquema, não dado). Equações: equacoes/gera_equacoes_svg.py.
# ===========================================================================
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blocos import *
from animacao import *          # slides animados: animado(), faixa(), nova(); regras em references/animacoes.md

AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(AQUI, "aula")                       # uma pasta por deck (aula1/, aula2/ …)
TITULO_AULA = "[Título curto da aula]"                   # vai no rodapé de todos os slides (só o título)
EYEBROW_CAPA = "[Área] | [Disciplina] | Parte I"

# imagens já subidas ao artifact: blobs.json = {"nome_da_figura": "/_blob/<id>"}; faltantes viram /_blob/PENDENTE
_B = json.load(open(os.path.join(AQUI, "blobs.json"))) if os.path.exists(os.path.join(AQUI, "blobs.json")) else {}
IMG = lambda nome: _B.get(nome, "/_blob/PENDENTE")

d = Deck(f"[Nome do deck] — {TITULO_AULA}", rodape=TITULO_AULA, raiz=SAIDA)

# ============================ ABERTURA =====================================
d.capa(EYEBROW_CAPA, "[Título da aula]", "[Subtítulo de uma ou duas linhas]", AUTOR, INST,
       nota="De onde vem o conteúdo, duração sugerida, o que é ILUSTRATIVO e o que tem selo 'complemento'.")
capa_sem_autor(d, "capa_sem_autor", EYEBROW_CAPA, "[Título da aula]", "[Subtítulo de uma ou duas linhas]",
               nota="Versão da capa sem identificação do autor. Na apresentação, use esta ou a anterior e oculte a outra.")

d.conteudo("roteiro", "Roteiro", "[Frase do roteiro]",
           tabela_al(["Bloco", "Tema"], [["1", "[tema do bloco 1]"], ["2", "[tema do bloco 2]"], ["3", "[tema do bloco 3]"]],
                     [12, 88], ["center", "center"], ["center", "left"], tam=28),
           nota="Tempos por bloco ficam aqui na nota, não no slide.")

# ============================ BLOCO 1 ======================================
d.divisoria("b1", "1", "[Título do bloco]", "[Objetivo do bloco em uma frase]", nota="Bloco 1, [n] min.")

d.destaque("perg1", "Pergunta para a turma", "[Pergunta que abre o bloco?]", "Deixe a turma responder antes de avançar.",
           nota="Resposta esperada no próximo slide.")

d.conteudo("resp1", "[Eyebrow]", "[Título ≤ 35 caracteres]",
           grade(mini("[Item 1]", "[texto curto]"), mini("[Item 2]", "[texto curto]", ACC), mini("[Item 3]", "[texto curto]"),
                 colunas=3),
           nota="[fonte e o que falar]")

d.conteudo("fig1", "[Eyebrow]", "[Título]",
           figura(IMG("fig_exemplo"), "[descrição do que a figura mostra]",
                  eq("inverso", "[leitura da equação para leitor de tela]")
                  + lado("[Primeiro ponto, 1–2 linhas.]", "[Segundo ponto.]", "[Terceiro ponto.]")),
           nota="Figura ILUSTRATIVA de gera_figuras.py: [modelo]. [fonte]")

# Slide animado: fonte em figuras/anim_<nome>.html (nova("<nome>") cria a partir do molde; anim_exemplo.html é um
# molde preenchido). Título em UMA linha; abaixo, só uma faixa de cartões curtos (≤ ~105 caracteres cada).
animado(d, "anim1", "[Eyebrow]", "[Título ≤ 35 caracteres]", "exemplo",
        faixa(("[Rótulo 1]", "[O que olhar na animação, 1–2 linhas.]"), ("[Rótulo 2]", "[A conclusão, 1–2 linhas.]", ACC)),
        nota="[~60 s] (deixar a animação rodar) [fala em 1ª pessoa, com (apontar: ...) para cada parte] — Apoio: "
             "[fonte dos dados da animação; ILUSTRATIVO se for modelo; duração do ciclo].")

d.conteudo("eq1", "[Eyebrow]", "[Título]",
           eqbox(eq("tg43", "[leitura da equação]"))
           + grade(mini("[termo 1]", "[significado]"), mini("[termo 2]", "[significado]", ACC), colunas=2),
           nota="[referência da equação]")

d.conteudo("passos1", "[Eyebrow]", "[Título]",
           cadeia(["[etapa 1]", "[etapa 2]", "[etapa 3]", "[etapa 4]"], colunas=4)
           + para("[frase que amarra a sequência]", tam=30),
           nota="[fonte]")

d.conteudo("tab1", "[Eyebrow]", "[Título]",
           tabela(["[Coluna 1]", "[Coluna 2]", "[Coluna 3]"], [["[a]", "[b]", "[c]"], ["[d]", "[e]", "[f]"]], [30, 35, 35], tam=28),
           complemento=True,
           nota="COMPLEMENTO: conteúdo de livro-texto que não está no material de origem; diga qual e confira.")

d.conteudo("num1", "[Eyebrow]", "[Título]",
           row(num_esq("[nº]", "[legenda]", BLUE, tam=80), num_esq("[nº]", "[legenda]", ACC, tam=80), num_esq("[nº]", "[legenda]", DARK, tam=80))
           + para("[contexto do número; todo número vem da fonte ou de conta explícita na nota]", tam=30),
           nota="OPCIONAL (pular se faltar tempo). [fonte e conta]")

# ============================ FECHAMENTO ===================================
d.destaque("conclusao", "Para levar", "[Frase-síntese da aula.]", "[Ponte para a próxima aula ou aplicação.]",
           escuro=True, nota="Fechamento.")
referencias(d, "referencias", ["[Autor A et al. (ano). Título. Revista vol:páginas.]", "[…]"],
            nota="Referências lidas para esta aula; complementos sinalizados nos slides.")

d.salva(secoes={"s0": ("Abertura e roteiro", "capa"), "s1": ("[Bloco 1]", "b1"), "s2": ("Fechamento e referências", "conclusao")})
