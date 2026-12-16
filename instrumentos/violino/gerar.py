"""Toca uma melodia com gravações reais de violino: notas ligadas, deslize do dedo, corpo e sala.
Uso: python gerar.py saida.wav "G4:1 B4:1 D5:1.5 C5:3" [--deslize 55] [--corpo 45] [--sala 45] [--distante]
Cada item é nota:segundos (aceita # e b, de G3 a C6). Os controles vão de 0 a 100."""
import argparse, re, wave
from pathlib import Path
import numpy as np
SR = 44100; rng = np.random.default_rng(37)

def semi(n):
    m = re.fullmatch(r'([A-G])([#b]?)(\d)', n)
    if not m: raise SystemExit(f'Nota inválida: {n}')
    return dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)[m[1]] + {'': 0, '#': 1, 'b': -1}[m[2]] + 12*int(m[3])

def abre(p):
    with wave.open(str(p)) as w: x = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, w.getnchannels()).mean(1)/32768
    return x/np.sqrt((x[SR//2:8*SR]**2).mean())*.1  # as gravações têm volumes diferentes

def le(x, pos):  # leitura com velocidade variável (interpolação cúbica)
    i = np.clip(pos.astype(int), 1, len(x)-3); u = pos-i; a, b, c, d = x[i-1], x[i], x[i+1], x[i+2]
    return b+.5*u*(c-a+u*(2*a-5*b+4*c-d+u*(3*(b-c)+d-a)))

def suave(u): u = np.clip(u, 0, 1); return u*u*(3-2*u)

def frase(notas, AM, deslize):
    """Uma arcada só: só a primeira nota ataca; nas trocas, as duas notas percorrem a mesma curva de altura."""
    al = [semi(n) for n, _ in notas]; dur = [d for _, d in notas]; tot = sum(dur); G = min(.05+deslize/100*.5, min(dur)*.45)
    o = np.zeros(int((tot+.7)*SR)); s = 0
    for i, d in enumerate(dur):
        fim = i == len(dur)-1; ini = s-G if i else s; e = s+d; nat = min(AM, key=lambda k: (abs(k-al[i]), -k))
        a = int(ini*SR); n = min(int((e+.6)*SR), len(o))-a; t = ini+np.arange(n)/SR; h = np.full(n, float(al[i]))
        if i: h += (al[i-1]-al[i])*(1-suave((t-ini)/G))
        if not fim: h += (al[i+1]-al[i])*suave((t-(e-G))/G)
        pos = (.7+i % 8*.35 if i else 0)*SR+np.cumsum(2**((h-nat)/12)); X = min(.12, G*.6)
        sobe = np.clip((t-(s-G/2-X/2))/X, 0, 1) if i else np.clip((t-s)/.06, 0, 1)
        desce = np.clip((t-(e-.1))/.6, 0, 1) if fim else np.clip((t-(e-G/2-X/2))/X, 0, 1)
        o[a:a+n] += le(AM[nat], pos)*np.sin(sobe*np.pi/2)*np.cos(desce*np.pi/2); s = e
    return o*np.interp(np.arange(len(o))/SR, [0, .43*tot, .6*tot, tot], [1.1, 1.9, 2.1, .5])  # cresce e morre

def conv(x, h): m = len(x)+len(h)-1; return np.fft.irfft(np.fft.rfft(x, m)*np.fft.rfft(h, m), m)[:len(x)]
def abafa(x, fc): X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/SR); return np.fft.irfft(X/(1+(f/fc)**4)**.5, len(x))
def igual(h): return h/np.sqrt((h**2).mean())*.00125
def ir_corpo():  # ressonâncias típicas da caixa do violino
    t = np.arange(int(.25*SR))/SR; M = [(275, 1, 14), (460, 1.2, 18), (545, 1, 20), (700, .5, 26), (880, .5, 30)]+[(1000+i*95+i*37 % 50, .32, 45+i*2) for i in range(26)]
    return igual(sum(a*np.sin(2*np.pi*f*t+f)*np.exp(-t*q) for f, a, q in M))
def ir_sala():
    t = np.arange(int(2.4*SR))/SR; y = np.convolve(rng.uniform(-1, 1, len(t)), .35*.65**np.arange(60))[:len(t)]
    return igual(np.where(t < .012, 0, y*np.exp(-t*2.9)))

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('saida'); p.add_argument('melodia'); p.add_argument('--distante', action='store_true')
    for n, v in (('deslize', 55), ('corpo', 45), ('sala', 45)): p.add_argument('--'+n, type=float, default=v)
    a = p.parse_args()
    try: notas = [(n, float(d)) for n, d in (x.split(':') for x in a.melodia.split())]
    except ValueError: p.error('escreva a melodia como "G4:1 B4:1.5"')
    if not notas or min(d for _, d in notas) < .15 or max(d for _, d in notas) > 8: p.error('cada nota deve durar de 0.15 a 8 segundos')
    if not all(semi('G3') <= semi(n) <= semi('C6') for n, _ in notas): p.error('use notas de G3 a C6')
    AM = {semi(re.search(r'_([A-G]\d)_f', f.name)[1]): abre(f) for f in sorted((Path(__file__).parent/'gravacoes').glob('*.wav'))}
    x = np.pad(frase(notas, AM, a.deslize), (0, int(1.6*SR))); x = x+a.corpo/50*conv(x, ir_corpo())
    if a.distante: x = abafa(x, 1700); x = .3*x+a.sala/15*conv(x, ir_sala())
    else: x = x+a.sala/80*conv(x, ir_sala())
    n = int(.3*SR); x[-n:] *= np.linspace(1, 0, n); x *= .8/np.abs(x).max()
    with wave.open(a.saida, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes())
    print(f'{a.saida}: {len(x)/SR:.1f} s')
