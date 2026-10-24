# Regras de conteúdo

## Fontes e números
- Ordem de preferência: material da pasta da aula → decks/aulas anteriores do usuário → PDFs locais de referência →
  PubMed (metadados, resumo, texto do PMC) → web de fontes primárias (sociedades, normas, reguladores, relatórios).
- Todo número no slide tem origem dita na nota: "Autor (ano), seção/tabela" ou "conta explícita: …".
- Resultados de figuras de modelo levam "ILUSTRATIVO" na nota e dizem o modelo (ex.: "fontes pontuais 1/r², sem atenuação").
- Registrar DOI nas notas e nas referências de tudo que veio do PubMed/web; ao usar PubMed, citar o DOI na resposta ao usuário.
- Não reproduzir trechos longos de texto protegido; resumir com as próprias palavras.

## Material não publicado
- Tese, dissertação ou artigo ainda não publicados do usuário NÃO entram: nem figura, nem número, nem citação, nem nota.
- Pode gerar figura "similar" a partir de dados publicados ou de modelo/conta feitos para a aula.
- Exceção: deck do próprio trabalho para a banca ou o orientador (qualificação, defesa, reunião de orientação). Aí os
  resultados do trabalho são o conteúdo, com a origem (capítulo, tabela, figura) na nota. As notas continuam legíveis
  por quem tem o link: compartilhar só com a banca. Reaproveitar para aula ou seminário aberto → a proibição volta.
- `checa_deck.py --proibir tese,<outros termos>` encontra resquícios (ignora síntese/hipótese/prótese).
- Se assets desse material já foram subidos ao artifact, apagar (`delete` com `path` = id) depois de republicar sem eles.

## Selos e marcas
- `complemento=True` (selo azul no slide): conteúdo de livro-texto que não está no material de origem; a nota diz qual
  parte e se foi conferida. Ao conferir em fonte primária, remover o selo e citar a fonte.
- "OPCIONAL (pular se faltar tempo)." no início da nota dos slides dispensáveis; a nota do roteiro lista quais são.
- Slide de pergunta (`d.destaque(... "Pergunta para a turma" ...)`) antes da resposta; não entregar a resposta no mesmo slide.

## Notas de apoio (`nota=`) em todo slide
- De onde vem o conteúdo (fonte, seção, tabela), o que falar, a conta por trás de cada número, ressalvas.
- Máximo de 4000 caracteres; qualquer pessoa com o link lê as notas: nada sigiloso, nada não publicado.

## Estrutura de uma aula
capa → capa sem autor (fora da contagem) → roteiro (Bloco | Tema) → para cada bloco: divisória, pergunta, resposta,
conteúdo (figura + coluna lateral, cards, tabelas, equações, cadeias) → fechamento (cadeia lógica + frase-síntese em
destaque escuro) → referências. Aulas longas: dividir em Partes I/II (um deck por parte), eyebrow da capa
"<Área> | <Disciplina> | Parte I".

## Casos clínicos ou estudos de caso didáticos
- Construídos sobre modelo explícito (dizer na nota que não é paciente/caso real).
- Contar uma história: plano/estado A com um problema → opções (grade de cards) → plano B → comparação (tabela/HDV).
- Números do caso saem do próprio gerador de figuras (gravar em `figuras/*_numeros.json` e ler no gerador da aula).
