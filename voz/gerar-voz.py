"""Grava a missão e as coloca dentro do index.html.

Uso: python gerar-voz.py <pasta do modelo vits-piper-pt_BR-faber-medium> [index.html]
Rode de novo sempre que o texto da missão ou do final, o nome de um mundo ou um texto de ESTACAO (Mundo 1), de CRISTAIS (Mundo 2), de FLORESTA (Mundo 3), de MORADORES (Mundo 4), de TEMPO (Mundo 5), de DOCES (Mundo 6) ou de AMIZADE (Mundo 7) mudar.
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
# Mundo 2: missão, avisos, nome de cada cristal-modelo e quantos faltam. As frases têm de ser iguais às de look() e left(), no index.html.
cri = json.loads(re.search(r'<script id="missao2">const CRISTAIS = (.*?);</script>', html, re.S)[1])
frases[cri['missao']] = re.sub(r'^Olá, \{nome\}! ', '', cri['missao']) + ' Vá para o portal do Mundo dois.'
for k in ('ordem', 'certo', 'sair'): frases[cri[k]] = cri[k]
for forma, genero in cri['formas'].values():
    for cor in cri['cores'].values(): t = f'Procure os cristais iguais ao modelo: {forma} {cor[genero]}.'; frases[t] = t
for t in ['Falta um cristal.'] + [f'Faltam {n} cristais.' for n in ('dois', 'três', 'quatro', 'cinco')]: frases[t] = t
# Mundo 3: missão, avisos e o próximo lugar
flo = json.loads(re.search(r'<script id="missao3">const FLORESTA = (.*?);</script>', html, re.S)[1])
frases[flo['missao']] = re.sub(r'^Olá, \{nome\}! ', '', flo['missao']) + ' Vá para o portal do Mundo três.'
for k in ('ordem', 'certo', 'outra', 'sair'): frases[flo[k]] = flo[k]
for t in flo['siga'].values(): frases[t] = t
# Mundo 4: missão, avisos e as falas de cada morador
mor = json.loads(re.search(r'<script id="missao4">const MORADORES = (.*?);</script>', html, re.S)[1])
frases[mor['missao']] = re.sub(r'^Olá, \{nome\}! ', '', mor['missao']) + ' Vá para o portal do Mundo quatro.'
for k in ('ordem', 'sair'): frases[mor[k]] = mor[k]
for m in mor['moradores']:
    for k in ('siga', 'antes', 'conta', 'dica', 'certo', 'nao', 'faz', 'fim'):
        if k in m: frases[m[k]] = m[k]
# Mundo 5: missão, avisos, pistas e as falas de cada tarefa
tem = json.loads(re.search(r'<script id="missao5">const TEMPO = (.*?);</script>', html, re.S)[1])
frases[tem['missao']] = re.sub(r'^Olá, \{nome\}! ', '', tem['missao']) + ' Vá para o portal do Mundo cinco.'
for k in ('ordem', 'sair', 'praca', 'primeiro', 'agora', 'certo', 'esperaJa', 'esperaTarde', 'ultima', 'outraParte'): frases[tem[k]] = tem[k]
for t in tem['fazParte'] + tem['fazCastelo'] + list(tem['ponte'].values()) + list(tem['farol'].values()): frases[t] = t
for m in tem['tarefas']:
    for t in m['pistas']: frases[t] = t + '.'
    for k in ('siga', 'faz', 'fim'): frases[m[k]] = m[k]
# Mundo 6: missão, avisos, regras e o que fazer em cada etapa
doc = json.loads(re.search(r'<script id="missao6">const DOCES = (.*?);</script>', html, re.S)[1])
frases[doc['missao']] = re.sub(r'^Olá, \{nome\}! ', '', doc['missao']) + ' Vá para o portal do Mundo seis.'
for k in ('ordem', 'sair', 'praca', 'pegue', 'mudou', 'separou', 'caixa', 'fechado', 'teo', 'bolo'): frases[doc[k]] = doc[k]
for t in doc['regra'] + doc['erro']: frases[t] = t
# Mundo 7: missão, avisos, perguntas e respostas de cada etapa
ami = json.loads(re.search(r'<script id="missao7">const AMIZADE = (.*?);</script>', html, re.S)[1])
frases[ami['missao']] = re.sub(r'^Olá, \{nome\}! ', '', ami['missao']) + ' Vá para o portal do Mundo sete.'
for k in ('ordem', 'sair'): frases[ami[k]] = ami[k]
for e in ('equipe', 'viga', 'cores', 'convite', 'passeio'):
    for k, t in ami[e].items():
        if isinstance(t, str) and k != 'placa': frases[t] = t
for m in ami['equipe']['pedidos']:
    for k in ('pergunta', 'nao', 'certo'): frases[m[k]] = m[k]
for m in ami['cores']['rodadas'] + ami['convite']['rodadas']:
    for t in [m['conta'], m['certo']] + [n for n in m['nao'] if n]: frases[t] = t
def falado(t):                                              # o que a voz lê de outro jeito
    for a, b in (('Mundo 1', 'Mundo um'), ('Mundo 2', 'Mundo dois'), ('Mundo 3', 'Mundo três'), ('Mundo 4', 'Mundo quatro'), ('Mundo 5', 'Mundo cinco'), ('Mundo 6', 'Mundo seis'), ('Mundo 7', 'Mundo sete'), ('tem 5 etapas', 'tem cinco etapas'), ('tem 5 sóis', 'tem cinco sóis'), ('em 3 tarefas', 'em três tarefas'), ('tem 3 partes', 'tem três partes'), ('nos 3 círculos', 'nos três círculos'), ('os 5', 'os cinco'), ('das 3', 'das três'), ('as 3', 'as três'), ('as 5', 'as cinco'), ('os 6', 'os seis'), ('Ache 6', 'Ache seis'), ('’', "'")): t = t.replace(a, b)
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
