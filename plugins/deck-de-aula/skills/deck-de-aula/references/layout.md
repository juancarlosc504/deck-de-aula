# Layout e orçamento visual

Canvas 1920 × 1080; margens de 128 px; slide de conteúdo com `padding: 128px 128px 160px` → **792 px** úteis na vertical.

## Cabeçalho
- Eyebrow laranja em caixa alta (24 px) + título Source Serif 4 a 64 px: ≈ 176 px com título de 1 linha, ≈ 246 px com 2.
- Título ≤ ~35 caracteres por linha. Sobra para o corpo: ≈ 616 px (título de 1 linha).

## Alturas de referência (somar e comparar com 616 px)
| Bloco | Altura aproximada |
|---|---|
| `para(..., tam=28–30)` | linhas × tam × 1,45 |
| `card` (3 lado a lado, texto 28 px) | 36 + 14 + linhas × 40,6 + 72 |
| `mini` (grade de 3–4, texto 26 px) | 36 + 10 + linhas × 36,4 + 52 |
| `num_esq(tam=80)` | 80 + 12 + linhas × 39 + 80 |
| `passos` (34 px) | ≈ 88 por passo de 1 linha, 134 de 2 linhas; + 16 entre passos |
| `tabela(tam=26–28)` | ≈ 2,1 × tam por linha de texto em cada linha da tabela |
| `pergunta(tam=30–36)` | 24 + 10 + linhas × tam × 1,3 + 56 |
| `eqbox` | altura do SVG + 56 (corpo "g" ≈ 50–100 px; frações ≈ 100) |
| `linha_sim` / `titulo_sim` | a do texto ao lado (o símbolo não muda a altura da linha) |
| `figura(w=980, h=600)` | 600; coluna lateral com 636 px de largura (≈ 38 caracteres por linha a 28 px) |
| `imagem(w=1600, h=400–560)` + `para` | h + 36 + linhas × 43 |

Um slide = uma tela: nada rola nem fica abaixo do limite de `mede_slides.py --todos`. Passou do orçamento: encurte texto, reduza `h` da figura (≤ 540 com título de 2 linhas) ou divida o slide. Nunca baixe
fonte abaixo de 24 px.

## Larguras
- Uma palavra não pode ser mais larga que a caixa: ≈ 0,6 × tamanho da fonte por caractere.
- Números grandes em card de 1/3: ≤ 7 caracteres a 80–104 px.
- `parte(titulo, texto, larg=470)`: título até ≈ 26 caracteres a 30 px.

## Alinhamento
- Corpo justificado (`para`, `passos`, subtítulos); cards e legendas de número à esquerda (já fazem isso no `blocos.py`).
- Tabelas: primeira coluna à esquerda e as outras centralizadas (`tabela`); para outro arranjo use `tabela_al`.
- Roteiro: Bloco centralizado; Tema à esquerda com cabeçalho centralizado.

## Figuras
- Fundo transparente, exibidas sobre caixa branca com borda (`figura`, `imagem`).
- Folha de contato antes de subir: PIL com miniaturas de todas as figuras; procurar rótulo sobre curva, legenda sobre
  dados, sobreposição de texto, cantos em contornos desenhados.
- Rótulos com sinal de menos tipográfico (−) e vírgula decimal (`numero_br`, `virgula(ax)`).
