# Os Sete Portais

Jogo 3D de exploração que roda no navegador, no computador ou no celular. Você comanda um robozinho, acompanhado pelo cachorro robô Boby, em um planeta roxo ao pôr do sol. A aventura começa no centro de controle, onde a missão aparece em uma tela holográfica, e segue pelos sete portais ao pé das montanhas.

## Como jogar

1. Baixe os arquivos (botão **Code**, depois **Download ZIP**) e descompacte a pasta.
2. Abra o arquivo `index.html` em um navegador atual.
3. Clique no botão de iniciar na tela de abertura.

É preciso estar conectado à internet, porque a página carrega a biblioteca 3D (three.js) e a fonte das letras.

Os controles e as dicas estão no [manual do usuário](manual-do-usuario.pdf).

## O que tem na versão 1.0

- O mundo principal, o centro de controle e os sete mundos dos portais, ainda sem cenário nem tarefas próprias.
- Cinco modelos de robô, com o nome que o jogador quiser.
- O cachorro robô Boby, farejador que dá dicas.
- Missão falada em português.
- Robô, nome e ajustes guardados no navegador. As missões ainda serão criadas, e por enquanto a sala de controle indica sempre o Mundo 1.

## Arquivos

| Arquivo | Para que serve |
| --- | --- |
| `index.html` | O jogo completo |
| `manual-do-usuario.pdf` | Manual do usuário |
| `manual-fonte/` | Texto e imagens usados para gerar o manual |
| `voz/gerar-voz.py` | Grava as falas e as coloca dentro do `index.html`; rode de novo se os textos da missão ou do Boby mudarem |
| `rascunho-mundos-com-temas.html` | Rascunho antigo com temas para os sete mundos; não faz parte do jogo |
