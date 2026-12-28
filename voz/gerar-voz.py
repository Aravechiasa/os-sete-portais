"""Grava a missão e as coloca dentro do index.html.

Uso: python gerar-voz.py <pasta do modelo vits-piper-pt_BR-faber-medium> [index.html]
Rode de novo sempre que o texto da missão ou do final, o nome de um mundo ou um texto de ESTACAO (Mundo 1) mudar.
As falas do Boby têm outra voz: use gerar-voz-boby.py.
O que não mudou é reaproveitado: só os textos novos são gravados.
Precisa de: pip install "sherpa-onnx<2" numpy, e do ffmpeg.
Modelo (voz livre, CC0): https://github.com/k2-fsa/sherpa-onnx/releases/tag/tts-models
"""
import base64, json, pathlib, re, subprocess, sys
import numpy as np
import sherpa_onnx as so

pasta = pathlib.Path(sys.argv[1])
pagina = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else pathlib.Path(__file__).parent.parent / 'index.html')
html = pagina.read_text()
missao = html[html.index('const MISSION = {'):]
texto = re.search(r"text: '(.*?)'\n", missao)[1]
final = re.search(r"text: '(.*?)'\n", html[html.index('const FIM = {'):])[1]
nomes = ['Bip', 'Cubo', 'Hélio', 'Luna', 'Trovão']
numeros = ['um', 'dois', 'três', 'quatro', 'cinco', 'seis', 'sete']
corpo = re.sub(r'^Olá, \{nome\}! ', '', texto).replace('{nome}', 'robô')

tts = so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(num_threads=2, vits=so.OfflineTtsVitsModelConfig(
    model=str(next(pasta.glob('*.onnx'))), tokens=str(pasta / 'tokens.txt'), data_dir=str(pasta / 'espeak-ng-data')))))

def fala(t, ritmo=0.88, taxa='48k'):
    a = tts.generate(t, speed=ritmo)
    s = np.array(a.samples, np.float32)
    alto = np.flatnonzero(abs(s) > 0.01)
    s = s[max(0, alto[0] - 600):alto[-1] + 2500]
    s = (np.clip(s / abs(s).max() * 0.9, -1, 1) * 32767).astype('<i2')
    r = subprocess.run(['ffmpeg', '-v', 'error', '-f', 's16le', '-ar', str(a.sample_rate), '-ac', '1', '-i', '-',
                        '-ar', '22050', '-b:a', taxa, '-f', 'mp3', '-'], input=s.tobytes(), capture_output=True, check=True)
    print(f'{len(s) / a.sample_rate:5.1f} s  {len(r.stdout) // 1024:4d} KB  {t}')
    return base64.b64encode(r.stdout).decode()

antes = json.loads(re.search(r'<script id="voz">const VOICE = (.*?);</script>', html, re.S)[1])
dicas = antes['tips']                                      # falas do Boby: outra voz, gravada por gerar-voz-boby.py

# Mundo 1: missão, avisos e nomes das máquinas. A chave é o texto que aparece na tela.
est = json.loads(re.search(r'<script id="missao1">const ESTACAO = (.*?);</script>', html, re.S)[1])
frases = {est['missao']: re.sub(r'^Olá, \{nome\}! ', '', est['missao']) + ' Vá para o portal do Mundo um.'}
for k in ('ordem', 'certo', 'espera', 'sair', 'fim'): frases[est[k]] = est[k]
for m in est['maquinas']:
    t = f"Agora, ligue {m['artigo']} {m['nome']}. Fica {m['lado']} da estação."; frases[t] = t
def falado(t):                                              # o que a voz lê de outro jeito
    for a, b in (('Mundo 1', 'Mundo um'), ('’', "'")): t = t.replace(a, b)
    return t
prontas = antes.get('say', {})
diz = {k: prontas[k] if k in prontas else fala(falado(s), 0.9, taxa='32k') for k, s in frases.items()}

if antes['text'] == texto and antes['end'] == final:
    voz = {**antes, 'tips': dicas, 'say': diz}
else:
    voz = {'text': texto, 'end': final, 'hello': {n.lower(): fala(f'Olá, {n}!', 0.68) for n in nomes}, 'hi': fala('Olá, robô!', 0.68),
           'body': [fala(f'{corpo} Vá para o portal do {m}.') for m in mundos],   # frase inteira por mundo: separada, o "Vá" fica pouco claro
           'bye': fala(re.sub(r'^Parabéns, \{nome\}! ', 'Parabéns! ', final).replace('{nome}', 'robô')), 'tips': dicas, 'say': diz}
bloco = '<script id="voz">const VOICE = ' + json.dumps(voz, ensure_ascii=False).replace('</', '<\\/') + ';</script>'
html, n = re.subn(r'<script id="voz">.*?</script>', lambda m: bloco, html, flags=re.S)
assert n == 1, 'marcador da voz não encontrado'
pagina.write_text(html)
