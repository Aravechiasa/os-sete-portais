# Os Sete Portais

Jogo 3D de exploração que roda no navegador, no computador ou no celular. Você comanda um robozinho, acompanhado pelo cachorro robô Boby, em um planeta roxo ao pôr do sol. A aventura começa no centro de controle, onde a missão aparece em uma tela holográfica, e segue pelos sete portais ao pé das montanhas.

## Como jogar

1. Baixe os arquivos (botão **Code**, depois **Download ZIP**) e descompacte a pasta.
2. Abra o arquivo `index.html` em um navegador atual.
3. Clique no botão de iniciar na tela de abertura.

É preciso estar conectado à internet, porque a página carrega a biblioteca 3D (three.js) e a fonte das letras.

Os controles estão no [manual do usuário](manual-do-usuario.pdf). Ele ainda descreve a versão 1.0, sem a missão do Mundo 1.

## O que tem na versão 1.8

- O mundo principal, o centro de controle e os sete mundos dos portais.
- A missão do Mundo 1: ligar as oito máquinas da estação na ordem certa, com mapa, pontos cardeais, montanhas com degraus, pontes que se montam, um labirinto e fogos de artifício no final. Os outros seis mundos ainda estão vazios.
- Cinco modelos de robô, com o nome que o jogador quiser.
- O cachorro robô Boby, farejador que dá dicas, com voz de menino.
- Missão falada em português.
- Robô, nome, ajustes e mundos concluídos guardados no navegador.

## Arquivos

| Arquivo | Para que serve |
| --- | --- |
| `index.html` | O jogo completo |
| `manual-do-usuario.pdf` | Manual do usuário, da versão 1.0 |
| `manual-fonte/` | Texto e imagens usados para gerar o manual |
| `voz/gerar-voz.py` | Grava as falas da missão e as coloca dentro do `index.html`; rode de novo se os textos da missão mudarem |
| `voz/gerar-voz-boby.py` | Faz o mesmo com as falas do Boby |
| `rascunho-mundos-com-temas.html` | Rascunho antigo com temas para os sete mundos; não faz parte do jogo |
