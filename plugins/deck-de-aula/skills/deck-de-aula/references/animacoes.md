# Animações (x-embed com canvas)

Uma animação é um `<x-embed>` fixado no slide: uma página pequena, isolada, com um `<canvas>` e JavaScript que
desenha em laço. Serve para **mecanismo e processo**, o que muda no tempo ou com um parâmetro: partículas
atravessando um meio, uma curva que se monta termo a termo, um produto de fatores, um parâmetro que varre uma faixa.
Não serve para enfeitar um gráfico estático (aí vai figura de `gera_figuras.py`) nem para texto que entra por etapas
(aí vai `data-build-in`).

Kit: `animacao.py` (molde, `nova`, `animado`, `faixa`), `quadro_anim.py` (quadros em tempos fixos),
`mede_slides.py` (medição no Chrome), `checa_deck.py` (checagens estáticas). Molde preenchido:
`figuras/anim_exemplo.html`.

## Fluxo

1. **Escolha.** Uma ideia por animação, e ela tem de ser a ideia do slide. Duas a seis animações por aula de uma hora
   costumam bastar; animação demais cansa e come tempo de fala.
2. **Fonte.** `nova("<nome>")` cria `figuras/anim_<nome>.html` a partir do molde. Escreva o desenho ali. A fonte é a
   verdade: o slide embute o arquivo inteiro, e `mede_slides.py` acusa slide e fonte diferentes. Corrigir sempre na
   fonte e regerar o slide; nunca editar só o slide.
3. **Quadros.** `python3 quadro_anim.py figuras/anim_<nome>.html /tmp/q 1 5 <fim>` e **olhe** os PNGs: rótulo sob
   curva, texto cortado no topo, cor errada no estado final. A fase final (conclusão em laranja) é a que mais importa.
4. **Slide.** `animado(d, sid, eyebrow, titulo, "<nome>", faixa(...), nota=...)` no `gera_aula`.
5. **Medida.** `python3 mede_slides.py <saida>`: título em 1 linha, conteúdo até y = 920, `x-embed` alinhado ao
   espaçador e igual à fonte. Código de saída 1 = corrigir antes de publicar.
6. **Checa e publica** como os outros slides (`checa_deck.py` acusa falta da guarda de foco, mais de 16 KB, mais de 8
   embeds e uso de rede).

## Regras do formato (o que quebra se não seguir)

- **Guarda de foco** logo depois de `<script>` (`animacao.GUARDA`, já no molde):
  `addEventListener('mousedown',e=>e.preventDefault(),true);addEventListener('focus',()=>{try{parent.focus()}catch(e){}});`
  Sem ela, um clique sobre a animação no modo apresentação dá foco ao embed, e o runtime do Slides desliga **todas**
  as animações do deck até recarregar a página.
- `x-embed` sempre fixado (`position:absolute`), no máximo 8 por slide, cada um com até 16 KB.
- Nada de rede: sem `fetch`, sem script ou imagem externa. Dados embutidos no próprio arquivo, com comentário da
  fonte (artigo, tabela, arquivo de simulação ou conta) e ILUSTRATIVO quando for modelo.
- Escala: o canvas desenha num sistema fixo `W0 × H0` (padrão 1664 × 420) e `rs()` escala para o tamanho real; desenhe
  sempre em coordenadas de `W0 × H0`.

## Layout do slide animado

- Título em **uma linha** (≤ ~35 caracteres a 64 px): o embed é fixado em y = `TOPO` (301 com título de 1 linha), e um
  título de 2 linhas o sobrepõe. `mede_slides.py` acusa.
- No fluxo, um espaçador da altura da animação (`animado` põe sozinho); abaixo dele, **só** uma `faixa` de 2 a 3
  cartões curtos (≤ ~105 caracteres cada), terminando até y = 920. Animação sem faixa pode crescer até `h` ≈ 580.
- O que a figura mostra vai no topo do canvas (26 px, negrito, azul-marinho); a conclusão substitui esse texto na fase
  final, em laranja. A faixa abaixo diz o que olhar e o que concluir; a nota diz o resto.

## Estilo dentro do canvas

- Cores do kit (o molde já declara `DARK`, `BODY`, `ACC`, `BLUE`, `LINE`, `MUTED`): azul para o que se observa,
  laranja **só** para o resultado no fim do ciclo, cinza para o que saiu de cena. Fundo branco com borda `LINE` e cantos
  de 16 px, como as figuras.
- Texto do canvas com no mínimo 24 px (no sistema `W0 × H0`); `system-ui` (as fontes do deck são da página, não chegam dentro do embed).
  Vírgula decimal e menos tipográfico com `vg(valor, casas)`.
- Rótulo que cruza linha ou curva: fundo branco translúcido atrás do texto. Curvas recortadas no retângulo do
  gráfico (`g.save(); g.rect(...); g.clip()`).
- Ciclo de 8 a 20 s, em fases (monta → mostra → conclui), que recomeça sozinho; a última fase fica parada ~4 s para a
  turma ler. Aleatoriedade só para partículas (o `quadro_anim` fixa a semente).
- Critério desenhado (limiar, faixa de incerteza) tem nome e fonte: diga o que é na legenda do canvas e na nota.

## Nota do slide animado

`[~tempo] (deixar a animação rodar) fala em 1ª pessoa, com (apontar: <parte>) para cada elemento da animação — Apoio:
fonte de cada número desenhado, o que é ILUSTRATIVO, duração do ciclo.` A fala acompanha as fases: o que aparece
primeiro, o que mudar de cor, a frase final. `checa_deck.py` avisa quando falta "(deixar a animação rodar)".
