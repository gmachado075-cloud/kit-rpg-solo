"""Dados reais. Uso: python rolar.py 1d20+3 2d6 d100"""
import random, re, sys
d = random.SystemRandom()
if len(sys.argv) < 2: sys.exit(__doc__)
for e in sys.argv[1:]:
    m = re.fullmatch(r'(\d*)d(\d+)([+-]\d+)?', e.lower())
    if not m or not 1 <= int(m[1] or 1) <= 1000 or int(m[2]) < 1: sys.exit(f'Não entendi "{e}". Exemplos: d20, 2d6+1')
    r = [d.randint(1, int(m[2])) for _ in range(int(m[1] or 1))]
    print(f'{e}: {r} = {sum(r) + int(m[3] or 0)}')
