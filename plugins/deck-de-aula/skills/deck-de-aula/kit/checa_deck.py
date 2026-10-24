#!/usr/bin/env python3
# ===========================================================================
# checa_deck.py — conferência antes de publicar (skill deck-de-aula).
# Uso: python3 checa_deck.py <pasta-do-deck> [--blobs blobs.json] [--proibir termo1,termo2] [--publicado lista.txt]
#   <pasta-do-deck> contém project/deck.json e project/slides/*.html (saída do gerador).
# Saída: relatório no terminal e <pasta-do-deck>/publicar.json = mapa `files` para o Artifact publish
#   (cada slide do order → ele mesmo; slides órfãos e os listados em --publicado que saíram do order → null).
# Código de saída 1 se houver ERRO (o que o formato de slide recusa ou o que quebra o deck).
# ===========================================================================
import json, os, re, sys, argparse

ap = argparse.ArgumentParser()
ap.add_argument("pasta")
ap.add_argument("--blobs", help="blobs.json {nome: '/_blob/<id>'} com os assets já subidos")
ap.add_argument("--proibir", default="", help="termos que não podem aparecer, ex.: material não publicado (vírgulas); 'tese' ignora síntese/hipótese/prótese")
ap.add_argument("--publicado", help="arquivo com ids já publicados (um por linha) para gerar remoções")
a = ap.parse_args()

raiz = os.path.abspath(a.pasta)
deck = json.load(open(os.path.join(raiz, "project", "deck.json"), encoding="utf-8"))
ordem = deck["order"]
pasta_sl = os.path.join(raiz, "project", "slides")
erros, avisos = [], []

# 1. ids: caixa, padrão e arquivos
if len({s.lower() for s in ordem}) != len(ordem):
    erros.append("ids que só diferem na maiúscula: " + ", ".join(s for s in ordem if [x.lower() for x in ordem].count(s.lower()) > 1))
for s in ordem:
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,64}", s):
        erros.append(f"id inválido: {s}")
    if not os.path.exists(os.path.join(pasta_sl, s + ".html")):
        erros.append(f"slide do order sem arquivo: {s}")
orfaos = sorted(f[:-5] for f in os.listdir(pasta_sl) if f.endswith(".html") and f[:-5] not in ordem)
if orfaos:
    avisos.append("arquivos fora do order (vão como null no publicar.json): " + ", ".join(orfaos))
for k, sec in deck.get("sections", {}).items():
    if sec["start"] not in ordem:
        erros.append(f"seção {k} começa em slide inexistente: {sec['start']}")

blobs = set(json.load(open(a.blobs)).values()) if a.blobs and os.path.exists(a.blobs) else None
proib = [t.strip() for t in a.proibir.split(",") if t.strip()]
ignora = re.compile(r"s[íi]ntese|hip[óo]tese|pr[óo]tese|antítese", re.I)

# 2. cada slide
for s in ordem:
    p = os.path.join(pasta_sl, s + ".html")
    if not os.path.exists(p):
        continue
    h = open(p, encoding="utf-8").read()
    if len(re.findall(r"<section\b", h)) != 1 or f'<section id="{s}"' not in h:
        erros.append(f"{s}: precisa de exatamente um <section id=\"{s}\">")
    if "<aside>" in h and not h.rstrip().endswith("</aside>\n</section>") and not re.search(r"</aside>\s*</section>\s*$", h):
        avisos.append(f"{s}: <aside> deve ser o último filho da section")
    if "data:" in h and re.search(r"src=['\"]data:", h):
        erros.append(f"{s}: imagem como data: URI (use asset /_blob/)")
    if re.search(r"<img[^>]+src=['\"]https?://", h):
        erros.append(f"{s}: imagem por URL externa (use asset /_blob/)")
    for m in re.finditer(r"<svg\b.*?</svg>", h, flags=re.S):
        if len(m.group(0).encode()) > 52 * 1024:
            erros.append(f"{s}: <svg> com {len(m.group(0).encode()) // 1024} KB (limite 52 KB)")
    embs = re.findall(r"<x-embed\b[^>]*>(.*?)</x-embed>", h, flags=re.S)
    if len(embs) > 8:
        erros.append(f"{s}: {len(embs)} x-embed (limite 8 por slide)")
    for i, e in enumerate(embs, 1):
        if len(e.encode()) > 16 * 1024:
            erros.append(f"{s}: x-embed {i} com {len(e.encode()) // 1024} KB (limite 16 KB)")
        if "addEventListener('focus'" not in e or "preventDefault" not in e:
            erros.append(f"{s}: x-embed {i} sem a guarda de foco (animacao.GUARDA): um clique desliga as animações do deck")
        if re.search(r"\b(fetch|XMLHttpRequest)\b|src=['\"]https?:", e):
            erros.append(f"{s}: x-embed {i} busca algo na rede (dados têm de vir embutidos)")
    if embs and not re.search(r"\(deixar a anima", h):
        avisos.append(f"{s}: slide animado sem '(deixar a animação rodar)' na nota")
    for t in re.findall(r"font-size:(\d+)px", h):
        if int(t) < 24:
            avisos.append(f"{s}: font-size {t}px (mínimo do estilo: 24px)")
    if "/_blob/PENDENTE" in h:
        erros.append(f"{s}: imagem ainda sem upload (/_blob/PENDENTE)")
    if blobs is not None:
        for b in set(re.findall(r"/_blob/[0-9a-f]{32}", h)) - blobs:
            avisos.append(f"{s}: {b} não está no blobs.json")
    texto = re.sub(r"<[^>]+>", " ", h)
    for termo in proib:
        for m in re.finditer(re.escape(termo), texto, flags=re.I):
            janela = texto[max(0, m.start() - 6): m.end() + 6]
            if termo.lower() == "tese" and ignora.search(janela):
                continue
            avisos.append(f"{s}: termo proibido '{termo}': …{texto[max(0, m.start() - 40): m.end() + 40].strip()}…")

# 3. mapa de publicação
files = {f"project/slides/{s}.html": f"project/slides/{s}.html" for s in ordem}
for s in orfaos:
    files[f"project/slides/{s}.html"] = None
if a.publicado and os.path.exists(a.publicado):
    for s in open(a.publicado).read().split():
        if s not in ordem:
            files[f"project/slides/{s}.html"] = None
json.dump(files, open(os.path.join(raiz, "publicar.json"), "w"), ensure_ascii=False, indent=0)

for e in erros:
    print("ERRO  ", e)
for w in avisos:
    print("aviso ", w)
print(f"\n{len(ordem)} slides · {len(erros)} erro(s) · {len(avisos)} aviso(s) · mapa: {os.path.join(raiz, 'publicar.json')}")
sys.exit(1 if erros else 0)
