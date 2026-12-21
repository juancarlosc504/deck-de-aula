---
name: deck-de-aula
description: Monta aulas completas em slides (artifact Slides do claude.ai) para QUALQUER tema, a partir de um esquema de aula e da literatura de uma pasta, num estilo acadêmico sóbrio (creme, azul-marinho e laranja; Source Serif 4 + IBM Plex Sans), com equações em LaTeX→SVG, figuras geradas por .py (gráficos, modelos ilustrativos e esquemas desenhados por spline), animações em canvas (x-embed) para mecanismos e processos, notas de apoio em todo slide, conferência de fatos, capa com e sem autor e checagem antes de publicar. Serve também para o deck de um trabalho acadêmico próprio (qualificação, defesa, seminário). Use quando o usuário digitar /deck-de-aula, pedir "monte a aula", "faça as aulas a partir deste esquema", "deck de aula sobre X" ou "slides da aula com animações". Não usar para carrossel de rede social.
---

# Geração de deck de aula

Processo criado por Juan Carlos a partir de aulas de física médica para residentes, generalizado para qualquer tema.
Kit em `kit/`, exemplos de um tema específico em `exemplos/`, detalhes em `references/`.
`<skill>` abaixo é a pasta desta skill (a que contém este SKILL.md): `~/.claude/skills/deck-de-aula` na instalação
avulsa, ou a pasta do plugin.

| Arquivo | Para quê |
|---|---|
| `kit/deck_estilo.py` | paleta, fontes, blocos básicos e a classe `Deck` (rodapé "título · n / N", `nao_conta` para slides fora da contagem) |
| `kit/blocos.py` | `card`/`num_esq` à esquerda, `mini`, `lado`, `pergunta`, `cadeia`, `parte`, `coluna`, `tabela_al`, `eq`/`eqbox`, `capa_sem_autor`, `referencias` |
| `kit/figuras_base.py` | estilo das figuras (Times + STIX, transparente, vírgula decimal), `salva`, `limpa`, `numero_br` |
| `kit/desenho.py` | esquemas desenhados: `fechada`, `tubo`, `pera`, `preenche`, `rotulo`, paleta `PAL` |
| `kit/equacoes/` | `gera_equacoes_svg.py` (LuaLaTeX + Garamond-Math → SVG) e `equacoes.py` (lista da aula) |
| `kit/gera_aula.py`, `kit/gera_figuras.py` | modelos a copiar e preencher |
| `kit/checa_deck.py` | conferência e mapa de publicação (`publicar.json`); acusa x-embed sem guarda de foco, > 16 KB, > 8 por slide |
| `kit/animacao.py` | slides animados: `MOLDE`, `nova(nome)` → `figuras/anim_<nome>.html`, `animado(d, ...)`, `faixa(...)` |
| `kit/quadro_anim.py` | quadros de uma animação em tempos fixos (PNG do próprio canvas) |
| `kit/mede_slides.py` | medição no Chrome: título em 1 linha, conteúdo até 920, x-embed alinhado e igual à fonte |
| `exemplos/` | anatomia pélvica e modelos de radioterapia (copiados só com `--exemplos`) |
| `references/conteudo.md` · `layout.md` · `publicacao.md` · `animacoes.md` | regras de conteúdo, orçamento visual, chamadas do Artifact e animações |

## Entradas

Esquema de aula do usuário (blocos e slides); pasta da aula com a literatura; público e duração; decks anteriores do
usuário sobre o tema (reaproveitar texto e figuras próprias). Se faltar o esquema, proponha um em uma linha por bloco e siga.

**Briefing em questionário.** Pergunte o que faltar (público, duração, número de slides, se há material não publicado,
se há modelo da instituição) em questionário curto: uma decisão por pergunta, de duas a quatro opções, cada uma com o
principal ganho e o principal custo em uma linha, a recomendada primeiro. Não pergunte o que o usuário já disse nem o
que os arquivos respondem.

**Deck de trabalho acadêmico.** Quando o deck é do próprio trabalho do usuário (qualificação, defesa, seminário):
o conteúdo sai do texto aprovado do trabalho, o kit vai para
`Deck/` ao lado do trabalho (`exporta.py <pasta-do-trabalho> --trabalho`), figuras em `Deck/figuras/`, roteiro e dados
em `Deck/fontes/`, e a literatura é a pasta de referências do trabalho (sem `literatura/` nem `MD/` novas).

## Passos

1. **Inventário.** Ache a pasta (`find … -iname "*<nome>*"`), liste a literatura, extraia texto para `MD/` (`pdftotext`;
   OCR se escaneado). Veja o que o esquema pede e a literatura não cobre: isso vira busca (passo 3) ou selo "complemento".
   Pergunte uma vez se há material **não publicado** (tese, artigo em revisão) e, se houver, não use nada dele, salvo no
   deck do próprio trabalho para banca ou orientador (ver `conteudo.md`).
2. **Kit.** `python3 <skill>/exporta.py "<pasta-da-aula>" [--exemplos]` → `<aula>/deck/`.
   Arrume a literatura em `<aula>/literatura/` (diga ao usuário se mover arquivos). Deck de trabalho acadêmico:
   `--trabalho` → `<pasta-do-trabalho>/Deck/`, sem mexer na pasta de referências do trabalho.
3. **Fatos.** Todo número sai de uma fonte lida ou de conta explícita (escrita na nota). O que não estiver nos PDFs:
   PubMed (metadados e texto do PMC) e web de fontes primárias (sociedades, normas, órgãos reguladores). Registre DOI.
   Não conferido → selo `complemento=True` e "conferir" na nota. Nunca inventar estatística.
4. **Figuras.** `gera_figuras.py` (um gerador por conjunto): dados publicados ou modelo/conta (marcar ILUSTRATIVO na
   nota); esquemas com `desenho.py`. Gere uma folha de contato (PIL) e **olhe** antes de subir; corrija sobreposição de
   rótulos, legendas, cantos. Nomes de arquivo distintos em minúsculas.
4b. **Animações.** Onde o slide explica um mecanismo ou processo (algo que muda no tempo ou com um parâmetro), use
   animação em vez de figura estática. `nova("<nome>")` cria `figuras/anim_<nome>.html` a partir do molde (cores do
   kit, guarda de foco, escala `W0 × H0`); o desenho fica nesse arquivo, que é a fonte embutida no slide por
   `animado(...)`. Olhe os quadros (`quadro_anim.py`, incluindo o estado final) antes de montar o slide. Título em uma
   linha, só uma `faixa` de cartões curtos abaixo; nota com "(deixar a animação rodar)" e "(apontar: …)". Dados com
   fonte comentada no arquivo, ILUSTRATIVO quando for modelo. Regras completas em `references/animacoes.md`.
5. **Equações.** Liste em `equacoes/equacoes.py` (`"g"` em caixa, `"m"` na coluna lateral) e rode o gerador.
   Toda fórmula do deck vira SVG (nunca texto com `<sub>` solto); cada `<svg>` ≤ 52 KB.
   O formato de slide não tem `<sub>` e recusa `<svg>` dentro de `<p>`, `<li>` ou `<h2>` (o slide fica travado na
   página). Símbolo com índice no começo de item ou de título (S_K, G_L, g_L(r)): escala `"s"` (texto, 32 px) ou
   `"t"` (título, 64 px), com `linha_sim(...)` / `titulo_sim(...)` — linha flex alinhada pela base, símbolo ao lado
   do texto, deslocado pela descida que o TeX informa. Índice no meio da frase: Unicode (r₀, θ₀, tᵢ) ou reescreva;
   em `<td>` só texto puro (μen/ρ).
6. **Artifacts.** `Artifact quickstart (intent slides, design_systems false)` → um `publish` com `type_url` por deck
   (`title`, `auto_open: "after_first_write"`). Suba as figuras como assets de cada deck (até 25 por chamada, caminhos
   relativos ao cwd) e grave `blobs.json` = {nome: url}. Ver `publicacao.md`.
7. **Gerador da aula.** Copie `gera_aula.py` por deck (`gera_aula1.py`, `gera_aula2.py`). Estrutura padrão:
   capa + `capa_sem_autor` (fora da contagem) → roteiro (`tabela_al`, colunas Bloco | Tema, sem tempo; Bloco
   centralizado, Tema à esquerda com cabeçalho centralizado) → por bloco: divisória, pergunta para a turma (destaque),
   resposta, conteúdo → fechamento (cadeia + destaque escuro) → referências (1–2 slides). Rodapé = só o título da aula.
   Nota de apoio em todo slide: fonte, o que falar, contas; "OPCIONAL (pular se faltar tempo)." nos dispensáveis.
8. **Conferir e publicar.** `python3 gera_aulaN.py` → `python3 checa_deck.py <saida> --blobs blobs.json` (zero ERRO) →
   `python3 mede_slides.py <saida> --todos` (zero aviso; cada slide cabe numa tela, sem nada abaixo do limite: se
   passar, encurte ou divida, nunca reduza fonte) →
   uma chamada `publish` com `url`, `root` = pasta de saída, `file_path` = `project/deck.json`, `files` = `publicar.json`.
9. **Revisões.** Ajuste pequeno de texto (palavra, número, título) o usuário pode fazer direto no artifact, no modo de
   edição; diga isso ao entregar. Se o contexto do artifact mostrar `edits`/versão nova, leia `project/deck.json` e os
   slides antes e leve a edição online para o gerador, senão a próxima geração a apaga. Republique só os slides alterados; se a contagem n / N mudou, todos; slide
   removido ou renomeado → `null` no `files`. Assets substituídos que não devem ficar (ex.: material não publicado):
   apague com `delete` + `path` = id.

## Regras que não mudam sem o usuário pedir

- Estilo do kit: creme `#F6F3EC`, azul-marinho `#1C2A3A`, laranja `#A34A1C`; Source Serif 4 600 nos títulos, IBM
  Plex Sans no texto; nada abaixo de 24 px; corpo justificado, exceto cards e legendas de número (à esquerda).
- Destaque visual (caixa escura em `cadeia`, cor) só quando o próprio slide explica o que ele significa.
- Selo "complemento" = conteúdo de livro-texto fora do material de origem; ILUSTRATIVO = figura de modelo.
- Material não publicado do usuário nunca entra em aula; figuras "similares" a partir de dados publicados podem.
  Exceção: o deck do próprio trabalho apresentado à banca ou ao orientador (qualificação, defesa, reunião de
  orientação) usa os resultados do trabalho. Se esse deck for reaproveitado para aula ou outro público, a proibição volta.
- Exercícios ficam para a apostila (Word/PDF), não nos slides, salvo pedido.
- Não renderizar nem tirar print do deck publicado para "conferir" sem o usuário pedir; a revisão visual slide a slide
  é uma etapa que o usuário agenda.
- Ids de slide e nomes de figura/equação únicos sem diferenciar maiúsculas (o disco do Mac não diferencia).

Detalhes: `references/conteudo.md` (fontes, selos, notas), `references/layout.md` (orçamento vertical, larguras,
tamanhos), `references/publicacao.md` (chamadas do Artifact, revisões, remoções) e `references/animacoes.md`
(quando animar, molde, layout do slide animado, guarda de foco, quadros e medição).
