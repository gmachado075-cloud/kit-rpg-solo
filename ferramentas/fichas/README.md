# Fichas em PDF

Para fichas com campos preenchíveis. **Trabalhe sempre numa cópia**: o arquivo é alterado no lugar. Os comandos usam o [uv](https://docs.astral.sh/uv/), que baixa as bibliotecas sozinho.

```
uv run --no-project --with pypdf python ferramentas/fichas/preencher.py copia.pdf
uv run --no-project --with pypdf python ferramentas/fichas/preencher.py copia.pdf "Vida=12" "Nome=Ana::10"
uv run --no-project --with pypdfium2 --with pillow python ferramentas/fichas/ver.py copia.pdf pagina.png
```

O primeiro lista os campos, o segundo preenche (`::10` fixa o tamanho da fonte) e o terceiro gera uma imagem da primeira página.
