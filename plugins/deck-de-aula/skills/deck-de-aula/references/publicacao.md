# Publicação no artifact Slides

## Criar (uma vez por deck)
1. `Artifact {action: "quickstart", intent: "slides", design_systems: false}` → devolve o `type_url` do tipo Slides.
2. `Artifact {action: "publish", type_url, title: "<Nome da aula>", auto_open: "after_first_write"}` → devolve a `url`.
   Guardar as urls no gerador da aula (comentário do topo) e na memória do projeto.

## Imagens
- `Artifact {action: "publish", url, asset: true, file_paths: ["figuras/a.png", …]}` — até 25 por chamada, caminhos
  relativos ao diretório de trabalho (rode `cd <aula>/deck` antes). Cada deck tem os próprios assets.
- Copiar as urls devolvidas para `blobs.json` = {"a": "/_blob/<id>", …}; o gerador lê com `IMG("a")`.
- Imagem trocada: subir a nova, atualizar `blobs.json`, republicar os slides e, se a antiga não pode ficar acessível,
  `Artifact {action: "delete", url, path: "<id>"}`.

## Publicar slides
- `python3 checa_deck.py <saida> --blobs blobs.json` → zero ERRO → `<saida>/publicar.json`.
- `Artifact {action: "publish", url, root: "<saida>", file_path: "<saida>/project/deck.json", files: <publicar.json>}`.
  `files` aceita lista de caminhos ou mapa {caminho: caminho | null}; `null` remove o arquivo do deck.
- Mudou `order`, seções, título ou fontes → mandar `deck.json`. Só texto de slides → mandar só os slides
  (`file_path` = um deles, `files` = os outros).
- A contagem "n / N" está em todos os slides: inserir/remover um slide que conta muda todos → republicar todos.
  Slides em `d.nao_conta` (ex.: `capa_sem_autor`) não mudam a contagem.

## Revisões e edições do usuário
- O contexto do artifact mostra `edits`/versão: se subiu, o usuário editou online. Antes de publicar:
  `Artifact {action: "read", url, path: "project/deck.json"}` e `read` dos slides que vai trocar; comparar com os
  arquivos locais (tamanho ou conteúdo). Se diferirem, incorporar a edição no gerador antes de republicar.
- Publicação recusada por versão mais nova: ler o que a recusa indicar, refazer a edição sobre essa versão.
- Se o usuário cancelar uma publicação, parar e esperar a instrução seguinte.

## Depois de publicar
- Dar os links ao usuário; lembrar que o artifact é privado até ele compartilhar pelo menu Share.
- Não abrir, renderizar nem tirar print para conferir sem o usuário pedir.
