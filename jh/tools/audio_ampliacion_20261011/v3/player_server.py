"""Servidor local de revisión musical con rangos HTTP, sólo para este encargo.

El servidor general 8765 no se modifica. Chromium necesita consultar el final
del OGG para duración y búsqueda fiables; responder 200 a Range rompe eso.
Un solo proceso/servidor, prioridad baja; no expone el resto del escritorio.
"""
from http.server import HTTPServer, BaseHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlsplit, unquote
import mimetypes
import os
import re

PLAYER = Path('/home/gerardo/Desktop/Braviestale-Audio-revision-20261011')
AUDIO = Path('/home/gerardo/Desktop/btm/jh/game/audio/ampliacion_20261011')
PREFIX = '/audio-revision-20261011/'


class Handler(BaseHTTPRequestHandler):
    def do_HEAD(self):
        self.send_file(False)

    def do_GET(self):
        self.send_file(True)

    def send_file(self, body):
        path = unquote(urlsplit(self.path).path)
        if path == '/': path = PREFIX
        if not path.startswith(PREFIX):
            self.send_error(404); return
        relative = path[len(PREFIX):] or 'index.html'
        target = (PLAYER/relative).resolve()
        if not (target.is_relative_to(PLAYER) or target.is_relative_to(AUDIO)) or not target.is_file():
            self.send_error(404); return
        size = target.stat().st_size
        start = 0; end = size-1; partial = False
        requested = self.headers.get('Range')
        if requested:
            match = re.fullmatch(r'bytes=(\d*)-(\d*)', requested.strip())
            if not match or not any(match.groups()):
                self.send_error(400,'Rango no válido'); return
            left,right = match.groups()
            if left:
                start = int(left); end = min(end,int(right)) if right else end
            else:
                length = int(right)
                if not length:
                    self.send_error(400,'Rango vacío'); return
                start = max(0,size-length)
            if start > end or start >= size:
                self.send_response(416)
                self.send_header('Content-Range',f'bytes */{size}')
                self.send_header('Content-Length','0'); self.end_headers(); return
            partial = True
        self.send_response(206 if partial else 200)
        self.send_header('Content-Type',mimetypes.guess_type(target)[0] or 'application/octet-stream')
        self.send_header('Accept-Ranges','bytes')
        self.send_header('Content-Length',str(end-start+1))
        self.send_header('Last-Modified',self.date_time_string(target.stat().st_mtime))
        self.send_header('Cache-Control','no-cache')
        if partial: self.send_header('Content-Range',f'bytes {start}-{end}/{size}')
        self.end_headers()
        if body:
            try:
                with target.open('rb') as f:
                    f.seek(start); remaining=end-start+1
                    while remaining:
                        block=f.read(min(65536,remaining))
                        if not block: break
                        self.wfile.write(block); remaining-=len(block)
            except (BrokenPipeError,ConnectionResetError):
                pass


if __name__ == '__main__':
    os.nice(19)
    if hasattr(os,'sched_getaffinity'):
        os.sched_setaffinity(0,{max(os.sched_getaffinity(0))})
    print('Revisión musical: http://127.0.0.1:8768'+PREFIX,flush=True)
    HTTPServer(('127.0.0.1',8768),Handler).serve_forever()
