#!/usr/bin/env python3
# ===========================================================================
# quadro_anim.py — quadros de uma animação de canvas (figuras/anim_*.html) em tempos fixos (skill deck-de-aula).
# Uso: python3 quadro_anim.py figuras/anim_<nome>.html <prefixo_saida> 1 5 12     → <prefixo>_1s.png, _5s.png, _12s.png
#
# O requestAnimationFrame é trocado por um laço que chama o quadro a cada 1/60 s até o tempo pedido, então partículas
# e tempos acumulados avançam como na página, sem depender do relógio. Math.random é fixado (quadros repetíveis).
# O PNG sai do próprio canvas (toDataURL) no tamanho W0 × H0 declarado na animação: o --screenshot do Chrome
# headless não pega o canvas desenhado fora do ciclo normal de pintura.
# Chrome: variável CHROME, senão o caminho padrão do macOS, senão google-chrome/chromium no PATH.
# ===========================================================================
import base64, os, re, shutil, subprocess, sys
from pathlib import Path


def chrome():
    for c in (os.environ.get("CHROME"), "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              shutil.which("google-chrome"), shutil.which("chromium"), shutil.which("chromium-browser")):
        if c and Path(c).exists():
            return c
    sys.exit("Chrome não encontrado: defina a variável CHROME com o caminho do executável")


PRE = """<script>
(()=>{let s=1;Math.random=()=>{s=(s*16807)%2147483647;return (s-1)/2147483646;};
let cb=null;window.requestAnimationFrame=f=>{cb=f;return 1;};
setTimeout(()=>{const T=%TEMPO%*1000;let t=0;while(cb&&t<=T){const f=cb;cb=null;f(t);t+=1000/60;}
const c=document.querySelector('canvas'),o=document.createElement('canvas');o.width=%W%;o.height=%H%;
o.getContext('2d').drawImage(c,0,0,%W%*devicePixelRatio,%H%*devicePixelRatio,0,0,%W%,%H%);
const p=document.createElement('pre');p.id='png';p.textContent=o.toDataURL();document.body.appendChild(p);},50);})();
</script>"""


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__ or "uso: quadro_anim.py <anim.html> <prefixo> <t1> [t2 ...]")
    src, pref, tempos = Path(sys.argv[1]), sys.argv[2], sys.argv[3:]
    html = src.read_text(encoding="utf-8")
    m = re.search(r"W0\s*=\s*(\d+)\s*,\s*H0\s*=\s*(\d+)", html)
    W, H = (int(m.group(1)), int(m.group(2))) if m else (1664, 420)
    exe = chrome()
    for t in tempos:
        pre = PRE.replace("%TEMPO%", t).replace("%W%", str(W)).replace("%H%", str(H))
        pg = Path(f"{pref}_{t}s.html")
        pg.write_text(html.replace("<body", pre + "<body", 1), encoding="utf-8")
        dom = subprocess.run([exe, "--headless=new", "--disable-gpu", f"--window-size={W},{H + 270}",
                              "--virtual-time-budget=5000", "--dump-dom", f"file://{pg.resolve()}"],
                             capture_output=True, text=True).stdout
        pg.unlink()
        m = re.search(r'<pre id="png">data:image/png;base64,([^<]+)', dom)
        if not m:
            print(f"{t} s: falhou"); continue
        png = f"{pref}_{t}s.png"
        Path(png).write_bytes(base64.b64decode(m.group(1)))
        print(png)


if __name__ == "__main__":
    main()
