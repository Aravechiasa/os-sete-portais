# Os Sete Portais

Jogo 3D de exploração que roda no navegador, no computador ou no celular. Você comanda um robozinho, acompanhado pelo cachorro robô Boby, em um planeta roxo ao pôr do sol. A aventura começa no centro de controle, onde a missão aparece em uma tela holográfica, e segue pelos sete portais ao pé das montanhas.

## Como jogar

Abra **https://aravechiasa.github.io/os-sete-portais/** em um navegador atual, no computador, no tablet ou no celular, toque em **INICIAR** e escolha quem vai jogar. Não é preciso instalar nada.

Também dá para baixar os arquivos (botão **Code**, depois **Download ZIP**), descompactar a pasta e abrir o `index.html`. Nos dois casos é preciso internet, porque a página carrega a biblioteca 3D (three.js) e a fonte das letras.

Os controles estão no [manual do usuário](manual-do-usuario.pdf). Ele ainda descreve a versão 1.0, sem as missões.

## O que tem na versão 3.5

O planeta principal, o centro de controle e uma missão em cada mundo:

1. **Estação**: ligar as oito máquinas na ordem certa.
2. **Vale dos Cristais**: achar os seis cristais iguais ao modelo.
3. **Floresta dos Cogumelos**: repetir as músicas de luzes e sons.
4. **Vila das Emoções**: descobrir como cada morador se sente e ajudar.
5. **Baía do Tempo**: organizar as tarefas do dia e acender o farol.
6. **Fábrica de Doces**: separar os doces quando a regra muda.
7. **Parque da Amizade**: construir uma roda-gigante com os amigos.

Há cinco modelos de robô para escolher, e o cachorro robô Boby dá dicas pelo caminho. As missões são faladas em português. Várias crianças podem usar o mesmo aparelho: a tela **Quem vai jogar?** guarda o robô, os ajustes e os mundos concluídos de cada uma. Tudo fica só no navegador daquele aparelho, então prefira usar um apelido. A própria tela permite tirar uma criança da lista, e a engrenagem tem o botão **Sair do jogo**.

## Arquivos

| Arquivo | Para que serve |
| --- | --- |
| `index.html` | O jogo completo |
| `manual-do-usuario.pdf` | Manual do usuário, da versão 1.0 |
| `manual-fonte/` | Texto e imagens usados para gerar o manual |
| `voz/gerar-voz.py` | Grava as falas da missão e as coloca dentro do `index.html`; rode de novo se os textos da missão mudarem |
| `voz/gerar-voz-boby.py` | Faz o mesmo com as falas do Boby |
| `rascunho-mundos-com-temas.html` | Rascunho antigo com temas para os sete mundos; não faz parte do jogo |
