# Violino com gravações reais

Transforma uma melodia escrita em notas num arquivo de som, com notas ligadas e deslize do dedo:

```
uv run --no-project --with numpy python instrumentos/violino/gerar.py player/sons/efeitos/violino.wav "G4:1 B4:1 D5:1.5 C5:3"
```

Cada item é `nota:segundos`. `--deslize`, `--corpo` e `--sala` vão de 0 a 100, e `--distante` deixa o som abafado e longe. Para uma versão do mesmo efeito ser sorteada, use uma pasta: `player/sons/efeitos/violino/1.wav`, `2.wav`.

As gravações em `gravacoes/` são da VSCO 2 Community Edition, em domínio público (CC0); veja [ORIGEM.txt](gravacoes/ORIGEM.txt). O método está explicado em [CRIAR_INSTRUMENTOS.md](../../player/CRIAR_INSTRUMENTOS.md), e serve de base para outros instrumentos.
