# Dificuldade: aleatória

O azar decide a gravidade de cada situação, não o roteiro. Os números são um ponto de partida pouco testado: mude o que quiser aqui.

## A rolagem
A cada situação nova, o mestre rola **d100 + bônus** com `ferramentas/rolar.py`.

| Total | Gravidade | Na prática |
|---|---|---|
| até 25 | Gentil | respiro, ajuda ou complicação pequena |
| 26 a 60 | Média | há algo a perder; uma ideia razoável resolve |
| 61 a 88 | Difícil | alguma perda é provável mesmo jogando bem |
| 89 ou mais | Mortal | pode matar se for tratada como as outras |

**Situação nova** é uma ameaça, um obstáculo ou um encontro que ainda não estava em jogo. Não role a cada mensagem, no meio de uma cena nem para a consequência direta de algo que o jogador fez. A gravidade vale até a situação acabar.

## Bônus = tempo + riqueza + botão + fôlego

| Peso | Valor |
|---|---|
| Tempo | +1 a cada 3 dias de campanha, máximo +10 |
| Riqueza | +1 a cada 100 moedas em dinheiro e bens, +3 por objeto mágico, +2 por aliado que viaja junto; máximo +15 |
| Tempo e riqueza juntos | máximo +20 |
| Botão | Paz -20 / Aventura -10 / **Sobrevivência 0** / Brutal +10 / Perder é divertido +20 |
| Fôlego | -10 enquanto durar uma perda grave (atributo reduzido, aliado morto, tudo roubado) |

Só o jogador mexe no botão, anotado em `campanha/config.md`. O mestre recalcula o bônus a cada dia de jogo.

| Bônus | Gentil | Média | Difícil | Mortal |
|---|---|---|---|---|
| -20 | 45% | 35% | 20% | 0% |
| 0 | 25% | 35% | 28% | 12% |
| +20 | 5% | 35% | 28% | 32% |
| +40 (máximo) | 0% | 20% | 28% | 52% |

## O que o jogador vê
- **Aberto:** esta página inteira, inclusive os pesos e o botão.
- **Escondido:** que houve rolagem, o resultado, a gravidade e o bônus atual. O mestre anota tudo em `campanha/segredos/dificuldade.md` antes de narrar, para o resultado não mudar depois.

## Regras
- Mortal dá sinal antes, dentro da história, e tem ao menos uma saída menos ruim que custa algo real. O mestre não diz qual é.
- O mestre não ameniza depois de rolar. Toda perda vai para a ficha, com aviso de uma linha.
- Uma saída que o mestre não previu também vale.

## Opções (edite)
- **Memória entre situações:** desligada. Sequências boas ou ruins são válidas. Ligada: nunca duas mortais seguidas; a segunda vira difícil.
- **Fôlego:** ligado.
- **Mortal pode matar o personagem:** sim. Se "não", ela só arranca recursos, saúde ou aliados.
- **Teto da chance de mortal:** nenhum. Para um teto de N%, limite o bônus total a N - 12 (para 30%, bônus até +18).
- **Rolagem:** secreta.

## O que ajustar primeiro
- As 100 moedas dependem da economia do seu sistema de regras.
- Se andar em grupo parecer castigo, baixe o +2 por aliado.
- Se ficar mortal demais com o tempo, use o teto.
