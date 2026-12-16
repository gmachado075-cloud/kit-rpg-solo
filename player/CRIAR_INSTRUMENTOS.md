# Criar um instrumento que não soe artificial

Guia para o Claude gerar sons de instrumentos. O violino é só o exemplo: foi com ele que isto foi aprendido.

**Confirmado** é o que uma pessoa ouviu e disse. **Hipótese** é o que parece certo, mas ninguém aprovou de ouvido ainda. Atualize as marcas conforme os testes.

## O que aprendemos
**Confirmado**
- O violino todo sintetizado (soma de harmônicos com vibrato e ruído) soou como sopro ou xilofone.
- Notas soltas coladas, mesmo de gravações reais, soaram como um teclado.
- Faltavam duas coisas: a ressonância do corpo do instrumento e o deslize do dedo entre as notas.

- Gravação real com notas ligadas, deslize, corpo e sala ficou usável, sem atrito nenhum.

**Hipótese**
- Um ruído de atrito do dedo na corda melhora o resultado. As tentativas até agora precisam ser trabalhadas: comece sem ele.

## Antes de começar
1. **Como o som nasce?** Sustentado (arco, sopro, voz) ou que morre sozinho (corda dedilhada, piano, percussão).
2. **O que o músico faz entre duas notas?** Desliza, religa, respira, abafa ou bate de novo. É aí que o som falso mais aparece.
3. **O que vibra junto?** Caixa de madeira, tubo, pele, metal.

## Gravação ou síntese
- **Gravação real** para instrumento acústico conhecido e melódico: o ouvido percebe logo o que está errado.
- **Síntese** para sons sem referência real (magia, zumbido, brilho), fundos graves e ruídos de gesto.
- **Frase inteira tocada por um músico** quando nota por nota não convencer. É o mais real, mas a melodia deixa de ser sua.
- Procure gravações com várias alturas, forças e jeitos de tocar. Mudar a altura em mais de 2 ou 3 semitons costuma deformar o timbre.

## Camadas, em ordem
Os números são do teste com violino: ponto de partida, não regra.

| Camada | O que fazer | No violino |
|---|---|---|
| Ataque | Só onde há gesto novo. Nota ligada não ataca de novo. | Só a primeira nota usa o começo da gravação; as outras entram a partir de 0,7 s ou mais |
| Continuidade | As notas se cruzam, sem silêncio nem salto de volume. | Troca de até 0,12 s no meio da transição |
| Deslize | As duas notas percorrem a mesma curva de altura enquanto trocam de lugar. Só se o instrumento permite. | De 0,05 a 0,55 s |
| Ruído do gesto | Arco, sopro, palheta, dedo ou tecla, baixo e só durante o gesto. | Ainda sem solução boa: deixe desligado |
| Corpo | Ressonâncias fixas e curtas, que não mudam com a nota. | 275, 460, 545, 700 e 880 Hz, e um grupo acima de 1000 Hz |
| Sala | Eco separado do corpo e bem mais longo. | 2,4 s |
| Dinâmica | A frase cresce e morre inteira; notas com o mesmo volume soam mecânicas. | Sobe até perto do fim e depois cai |

Em outros instrumentos, o peso muda: no piano e na percussão, cada nota tem ataque próprio e não há deslize; no sopro, contam a respiração e a língua; na corda dedilhada, o dedo na corda e o som que sobra.

Se o som for tocar no player, use pouca sala: a camada `sala` já põe reverberação por cima.

## Licença e download
- Leia a licença na página de origem, não em resumo de terceiros, e veja se ela cobre as gravações, e não só o programa.
- CC0 permite usar e repassar. CC BY pede crédito. "Uso não comercial", "uso pessoal" ou nenhuma licença: não repasse.
- Anote junto do som: origem, autor, licença e data.
- Pergunte ao usuário antes de baixar, com fonte e tamanho.

Exemplo: a VSCO 2 Community Edition (github.com/sgossner/VSCO-2-CE) tem instrumentos de orquestra e é indicada como CC0. Confirme na página antes de usar.

## Testar com a pessoa
O Claude não ouve o resultado. Pode confirmar que roda, que não estoura o volume e que a duração está certa, mas **só a pessoa diz se ficou bom**.

1. Faça uma página de teste separada, sem mexer no player nem nos sons em uso.
2. Use uma frase curta, de 5 a 10 segundos, com notas ligadas. Nota isolada esconde os problemas.
3. Ponha botões para comparar: versão antiga, gravação crua e versão nova.
4. Dê controles de 0 a 100 para o que for gosto: deslize, atrito, corpo e sala. Peça os números de volta.
5. Peça para abrir no navegador da pessoa. O painel de dentro do Claude pode não chegar à caixa de som.
6. Pergunte "com que isso se parece?" em vez de "ficou bom?". "Parece teclado" já aponta o conserto.
7. Mude uma coisa por vez. Só troque os sons em uso depois do ok, mantendo os nomes dos arquivos.

| A pessoa diz | Olhe primeiro |
|---|---|
| parece teclado | ataque repetido, falta de ligação e deslize |
| parece sopro ou xilofone | síntese pura: troque por gravação |
| seco, colado no ouvido | corpo e sala |
| mecânico | volume e tempo iguais demais |
| longe, embolado | sala demais |
