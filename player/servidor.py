"""Player local. Uso: python servidor.py [porta] | python servidor.py --lista
Os sons vêm das pastas em sons/: cada subpasta (ou arquivo solto) vira uma opção com o nome dela."""
import json, os, re, sys, webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit

AQUI = Path(__file__).resolve().parent
SONS, CAMPANHA = AQUI / 'sons', AQUI.parent / 'campanha'
EXT = {'.mp3', '.m4a', '.ogg', '.opus', '.wav', '.flac', '.aac', '.webm'}
PAGINAS = {'/': 'index.html', '/index.html': 'index.html', '/mapa.html': 'mapa.html'}
VIVOS = {'/tema.json', '/mapa.json', '/regiao.json', '/mundo.json'}
SALAS = {'pequena': 'Sala pequena', 'grande': 'Salão', 'curva': 'Caverna', 'corredor': 'Corredor de pedra', 'cripta': 'Cripta'}

def opcoes(tipo):
    pasta, r = SONS / tipo, {}
    if not pasta.is_dir(): return r
    for p in sorted(pasta.iterdir(), key=lambda p: p.name.lower()):
        arqs = sorted(a for a in p.rglob('*') if a.is_file()) if p.is_dir() else [p]
        arqs = [a.relative_to(SONS).as_posix() for a in arqs if a.suffix.lower() in EXT]
        if arqs: r.setdefault(p.name if p.is_dir() else p.stem, []).extend(arqs)
    return r

def config():
    nome = lambda k: k.replace('_', ' ').capitalize()
    c = {t: {k: {'nome': nome(k), 'ids': v} for k, v in opcoes(t).items()} for t in ('musica', 'ambiente')}
    c['sala'] = {k: {'nome': v, 'ids': []} for k, v in SALAS.items()}
    c['volumes'] = {'musica': 40, 'sala': 100, 'ambiente': 35}
    return c

def efeitos():
    return {k: {'nome': k.replace('_', ' ').capitalize(), 'cat': 'efeitos', 'arquivos': v} for k, v in opcoes('efeitos').items()}

class H(SimpleHTTPRequestHandler):
    def arquivo(self):
        u = unquote(urlsplit(self.path).path)
        if u in PAGINAS: return AQUI / PAGINAS[u]
        if u in VIVOS: return CAMPANHA / u[1:]
        if u.startswith('/sons/'):
            p = (AQUI / u[1:]).resolve()
            if p.is_relative_to(SONS) and p.suffix.lower() in EXT: return p
        return None  # nada além disso é servido, para não expor os segredos da campanha

    def translate_path(self, path):
        return str(self.arquivo() or AQUI / '__nao_existe__')

    def do_GET(self):
        u = urlsplit(self.path).path
        if u in ('/config.json', '/sfx.json'):
            b = json.dumps(config() if u == '/config.json' else efeitos(), ensure_ascii=False).encode()
            self.send_response(200); self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b); return
        p = self.arquivo(); m = re.fullmatch(r'bytes=(\d*)-(\d*)', self.headers.get('Range') or '')
        try:
            if not m or not any(m.groups()) or not p or not p.is_file(): return super().do_GET()
            tam = p.stat().st_size; a, b = m.groups()
            ini = int(a) if a else max(0, tam - int(b)); fim = min(int(b), tam - 1) if a and b else tam - 1
            if ini > fim:
                self.send_response(416); self.send_header('Content-Range', f'bytes */{tam}'); self.send_header('Content-Length', '0'); self.end_headers(); return
            self.send_response(206); self.send_header('Content-Type', self.guess_type(str(p)))
            self.send_header('Content-Range', f'bytes {ini}-{fim}/{tam}'); self.send_header('Content-Length', str(fim - ini + 1)); self.end_headers()
            with p.open('rb') as f:
                f.seek(ini); falta = fim - ini + 1
                while falta > 0 and (d := f.read(min(65536, falta))): self.wfile.write(d); falta -= len(d)
        except (ConnectionError, BrokenPipeError): pass

    def end_headers(self):
        self.send_header('Accept-Ranges', 'bytes'); self.send_header('Cache-Control', 'no-store'); super().end_headers()
    def log_message(self, *a): pass

if __name__ == '__main__':
    if '--lista' in sys.argv:
        if hasattr(sys.stdout, 'reconfigure'): sys.stdout.reconfigure(encoding='utf-8')
        for t in ('musica', 'ambiente', 'efeitos'):
            print(t + ':', ', '.join(f'{k} ({len(v)})' for k, v in opcoes(t).items()) or '(vazio)')
        print('sala:', ', '.join(SALAS)); sys.exit()
    porta = int(sys.argv[1]) if len(sys.argv) > 1 else 8777
    s = ThreadingHTTPServer(('127.0.0.1', porta), H)
    print(f'Player em http://127.0.0.1:{porta}/  (feche esta janela para parar)', flush=True)
    if '--sem-navegador' not in sys.argv: webbrowser.open(f'http://127.0.0.1:{porta}/')
    try: s.serve_forever()
    except KeyboardInterrupt: pass
