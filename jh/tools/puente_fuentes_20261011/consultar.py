#!/usr/bin/env python3
"""Consulta local de fuentes de Braviestale; sin acceso a sesiones de ChatGPT."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import sqlite3
import time

PROJECT = Path(__file__).resolve().parents[2]
INBOX = Path('/home/gerardo/Desktop/Braviestale-fuentes-locales')
DB = INBOX / 'indice.sqlite3'
BASE = [
    PROJECT / 'AGENTS.md',
    PROJECT / 'docs/arte/BRAVIESTALE_IDENTIDAD_VISUAL_REGIONAL_v1.md',
    PROJECT / 'docs/arte/BRAVIESTALE_BIBLIA_BG_v1.md',
    PROJECT / 'docs/arte/REGLA_DORADA_IMAGENES.md',
    PROJECT / 'docs/arte/identidad_regional_20261011/ENTREGA.md',
]

def connect():
    INBOX.mkdir(exist_ok=True)
    db = sqlite3.connect(DB)
    db.execute('CREATE TABLE IF NOT EXISTS files(path TEXT PRIMARY KEY, digest TEXT)')
    db.execute('CREATE VIRTUAL TABLE IF NOT EXISTS chunks USING fts5(path UNINDEXED, line UNINDEXED, body, tokenize="unicode61 remove_diacritics 2")')
    return db

def refresh(db):
    paths = {p for p in BASE if p.is_file()}
    # Wiki vigente editable; fuentes numeradas y respaldos conservan rol histórico.
    wiki = Path('/home/gerardo/Desktop/Braviestale-Wiki')
    paths.update(p for p in wiki.glob('*.md') if p.is_file())
    paths.update(p for p in INBOX.rglob('*') if p.is_file() and p.suffix.lower() in ('.md', '.txt', '.json'))
    for p in sorted(paths):
        if p.stat().st_size > 8 * 1024 * 1024:
            continue
        data = p.read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        old = db.execute('SELECT digest FROM files WHERE path=?', (str(p),)).fetchone()
        if old and old[0] == digest:
            continue
        lines = data.decode('utf-8-sig', errors='replace').splitlines()
        db.execute('DELETE FROM chunks WHERE path=?', (str(p),))
        # Overlapping fragments retain context around chunk boundaries.
        for start in range(0, len(lines), 25):
            body = '\n'.join(lines[start:start + 35])
            if body.strip():
                db.execute('INSERT INTO chunks(path,line,body) VALUES(?,?,?)', (str(p), start + 1, body))
        db.execute('INSERT OR REPLACE INTO files VALUES(?,?)', (str(p), digest))
    for (path,) in db.execute('SELECT path FROM files').fetchall():
        if Path(path) not in paths:
            db.execute('DELETE FROM chunks WHERE path=?', (path,))
            db.execute('DELETE FROM files WHERE path=?', (path,))
    db.commit()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('consulta', nargs='?', default='')
    parser.add_argument('--importar', type=Path)
    parser.add_argument('--limite', type=int, default=5)
    args = parser.parse_args()
    if not 1 <= args.limite <= 20:
        parser.error('--limite debe estar entre 1 y 20')
    if args.importar:
        source = args.importar.resolve()
        if not source.is_file() or source.suffix.lower() not in ('.md', '.txt', '.json'):
            parser.error('Importa un archivo existente .md, .txt o .json')
        if source.stat().st_size > 8 * 1024 * 1024:
            parser.error('Límite de esta primera versión: 8 MiB por archivo')
        INBOX.mkdir(exist_ok=True)
        target = INBOX / source.name
        if source != target:
            if target.exists() and target.read_bytes() != source.read_bytes():
                tag = hashlib.sha256(source.read_bytes()).hexdigest()[:10]
                target = INBOX / f'{source.stem}-{tag}{source.suffix}'
            shutil.copy2(source, target)
    started = time.perf_counter()
    with connect() as db:
        refresh(db)
        terms = re.findall(r'\w+', args.consulta, flags=re.UNICODE)
        if terms:
            expression = ' AND '.join('"' + term + '"' for term in terms)
            rows = db.execute('SELECT path,line,body FROM chunks WHERE chunks MATCH ? ORDER BY bm25(chunks) LIMIT ?', (expression, args.limite)).fetchall()
            result = {'consulta': args.consulta, 'fragmentos': [{'archivo': p, 'linea': int(line), 'texto': body} for p, line, body in rows]}
        else:
            result = {'fuentes': [p for (p,) in db.execute('SELECT path FROM files ORDER BY path')]}
        result['segundos'] = round(time.perf_counter() - started, 4)
        print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
