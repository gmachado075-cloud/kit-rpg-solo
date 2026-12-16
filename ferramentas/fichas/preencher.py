"""Preenche campos da primeira página de uma ficha em PDF, no próprio arquivo. Use numa cópia.
Uso: python preencher.py copia.pdf                       lista os campos
     python preencher.py copia.pdf "CAMPO=valor" ...     preenche; "CAMPO=valor::10" fixa a fonte em 10"""
import sys
from pathlib import Path
import pypdf
if len(sys.argv) < 2: sys.exit(__doc__)
p = Path(sys.argv[1])
def ler(q): return {k: str(f.get('/V', '')) for k, f in (pypdf.PdfReader(q).get_fields() or {}).items()}
antes = ler(p)
if len(sys.argv) == 2:
    for k, v in antes.items(): print(f'{k} = {v}')
    sys.exit()
novo = {}
for x in sys.argv[2:]:
    campo, _, valor = x.partition('='); valor, _, fonte = valor.partition('::')
    if campo not in antes: sys.exit(f'Campo não existe: {campo}')
    novo[campo] = (valor, '/Helv', float(fonte or 0))
w = pypdf.PdfWriter(clone_from=p); w.update_page_form_field_values(w.pages[0], novo, auto_regenerate=False)
tmp = p.with_suffix('.tmp'); w.write(tmp); depois = ler(tmp)
muda = {k: (antes[k], depois.get(k)) for k in antes if antes[k] != depois.get(k)}
if not set(muda) <= set(novo): tmp.unlink(); sys.exit('Outros campos mudariam; nada foi gravado.')
tmp.replace(p); print(muda or 'Nada mudou.')
