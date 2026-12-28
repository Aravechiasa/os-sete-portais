"""Grava as falas do Boby com a voz 5c (menino pequeno e divertido), que o Claudio escolheu, e as coloca no index.html.

Uso: python gerar-voz-boby.py <pasta do modelo kokoro-multi-lang-v1_0> [index.html] [--tudo]
Rode sempre que uma fala da lista BOBY ou o nome de um mundo mudar. Só as falas novas são gravadas; --tudo regrava todas.
Precisa de: pip install "sherpa-onnx<2" pyworld numpy, e do ffmpeg.
Modelo (Kokoro, Apache 2.0): https://github.com/k2-fsa/sherpa-onnx/releases/tag/tts-models
"""
import base64, json, pathlib, re, subprocess, sys, tempfile
import numpy as np
import pyworld as pw
import sherpa_onnx as so

tudo = '--tudo' in sys.argv
args = [a for a in sys.argv[1:] if a != '--tudo']
pasta = pathlib.Path(args[0])
pagina = pathlib.Path(args[1]) if len(args) > 1 else pathlib.Path(__file__).parent.parent / 'index.html'

# Receita da voz 5c
VOZES, VELOCIDADE, TOM, MELODIA, AR, AGUDOS, FORMANTES = {42: .5, 35: .5}, 1.0, 222, 1.4, .04, -4, 1.24

vozes = np.fromfile(pasta / 'voices.bin', np.float32).reshape(54, -1, 256)
vozes[0] = sum(p * vozes[i].copy() for i, p in VOZES.items())
mistura = pathlib.Path(tempfile.mkdtemp()) / 'voices.bin'
vozes.tofile(mistura)
tts = so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(num_threads=4, kokoro=so.OfflineTtsKokoroModelConfig(
    model=str(pasta / 'model.onnx'), voices=str(mistura), tokens=str(pasta / 'tokens.txt'), data_dir=str(pasta / 'espeak-ng-data'),
    lexicon=str(pasta / 'lexicon-us-en.txt'), lang='pt-br'))))

def fala(t):
    a = tts.generate(t, sid=0, speed=VELOCIDADE)
    sr, x = a.sample_rate, np.array(a.samples, np.float32)
    alto = np.flatnonzero(abs(x) > 0.01)
    x = x[max(0, alto[0] - 600):alto[-1] + 2500].astype(np.float64)
    f, tempo = pw.harvest(x, sr, f0_floor=90, f0_ceil=450)
    sp, ap = pw.cheaptrick(x, f, tempo, sr), pw.d4c(x, f, tempo, sr)
    f = np.where(f > 0, TOM * (np.maximum(f, 1) / np.median(f[f > 0])) ** MELODIA, 0)
    b = np.arange(sp.shape[1])
    sp = np.ascontiguousarray(np.array([np.interp(b / FORMANTES, b, q) for q in sp]))
    ap = np.ascontiguousarray(ap + (1 - ap) * AR * np.clip(np.linspace(0, sr / 2, ap.shape[1]) / 4000, 0, 1))
    y = pw.synthesize(f, sp, ap, sr).astype(np.float32)
    r = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(sr), '-ac', '1', '-i', '-', '-af',
                        f'treble=g={AGUDOS}:f=3000,acompressor=threshold=-22dB:ratio=2.5:attack=5:release=120,loudnorm=I=-18:TP=-2',
                        '-ar', '22050', '-b:a', '48k', '-f', 'mp3', '-'], input=y.tobytes(), capture_output=True, check=True)
    print(f'{len(y) / sr:5.1f} s  {len(r.stdout) // 1024:4d} KB  {t}', flush=True)
    return base64.b64encode(r.stdout).decode()

html = pagina.read_text()
boby = html[html.index('const BOBY = {'):]
boby = [t for t in re.findall(r"'([^'\n]*)'", boby[:boby.index('\n};')])]
mundos = ['Mundo ' + n for n in ('um', 'dois', 'três', 'quatro', 'cinco', 'seis', 'sete')]
voz = json.loads(re.search(r'<script id="voz">const VOICE = (.*?);</script>', html, re.S)[1])
antes = {} if tudo else voz['tips']
# o latido já é um som da página, então a voz começa depois do "Au, au!"
def dica(t, mundo=''):
    return fala(re.sub(r'^Au, au! ', '', t).replace('{mundo}', mundo))
voz['tips'] = {t: antes[t] if t in antes else [dica(t, m) for m in mundos] if '{mundo}' in t else dica(t) for t in boby}
bloco = '<script id="voz">const VOICE = ' + json.dumps(voz, ensure_ascii=False).replace('</', '<\\/') + ';</script>'
html, n = re.subn(r'<script id="voz">.*?</script>', lambda m: bloco, html, flags=re.S)
assert n == 1, 'marcador da voz não encontrado'
pagina.write_text(html)
