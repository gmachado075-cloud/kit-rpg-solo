# Kit de RPG solo com Claude

O Claude é o mestre; você joga no chat. Você escolhe o sistema, o estilo de narração, a dificuldade e as músicas.

## Precisa de
- Claude Code (aplicativo ou terminal).
- Python 3.9 ou mais novo, para os dados e o som.

## Começar
1. Baixe o kit (no GitHub: **Code > Download ZIP**), extraia onde quiser e abra o Claude Code nessa pasta.
2. Escreva "vamos começar". O Claude faz algumas perguntas e grava suas escolhas em `campanha/config.md`.
3. Se quiser som, coloque seus arquivos em `player/sons/` (veja o [guia](player/sons/LEIA-ME.md)), abra `iniciar.bat` e aperte "Tocar tudo". No Mac ou Linux: `python3 player/servidor.py`. O kit vem sem músicas.

## Personalizar
| O quê | Onde |
|---|---|
| Narração | escolha ou crie um arquivo em `estilos/` |
| Dificuldade | escolha ou crie um arquivo em `dificuldade/` |
| Músicas, ambientes e efeitos | pastas em `player/sons/` |
| Todo o resto | `campanha/config.md`, ou peça no chat |

Não abra `campanha/segredos/`: são as notas do mestre, com spoilers.
