"""Small file-overlay transaction with backups and conflict-safe recovery.
Only explicitly named files, never save slots/persistent state. No repository code runs.
"""
from pathlib import Path,PurePosixPath
import os,json,hashlib,tempfile

def digest(data):return hashlib.sha256(data).hexdigest()
def _safe(root,relative):
    p=PurePosixPath(relative)
    if p.is_absolute() or not p.parts or any(x in ('..','.git','saves','persistent') for x in p.parts) or '\\' in relative:
        raise ValueError('Ruta no autorizada: '+relative)
    candidate=root.joinpath(*p.parts)
    for node in (candidate,*candidate.parents):
        if node==root:break
        if node.is_symlink():raise ValueError('Enlace simbólico no autorizado: '+relative)
    if not candidate.resolve().is_relative_to(root):raise ValueError('Ruta fuera del proyecto')
    return candidate

def _hash(path):return digest(path.read_bytes()) if path.is_file() else None

def _atomic(path,data,mode=0o644):
    path.parent.mkdir(parents=True,exist_ok=True)
    fd,tmp=tempfile.mkstemp(prefix='.jh-overlay-',dir=path.parent)
    try:
        with os.fdopen(fd,'wb') as f:f.write(data);f.flush();os.fsync(f.fileno())
        os.chmod(tmp,mode);os.replace(tmp,path)
        try:
            directory=os.open(path.parent,os.O_RDONLY)
            try:os.fsync(directory)
            finally:os.close(directory)
        except OSError:pass  # Some FUSE filesystems do not support directory fsync.
    finally:
        if os.path.exists(tmp):os.unlink(tmp)  # Only this call's own temporary file.

def _journal(folder,state):
    _atomic(folder/'journal.json',json.dumps(state,ensure_ascii=False,indent=2).encode())

def recuperar(root,journal_dir,incluir_confirmada=False):
    root=Path(root).resolve();folder=Path(journal_dir);state=json.loads((folder/'journal.json').read_text())
    if state['root']!=str(root):raise ValueError('El journal pertenece a otro proyecto')
    if state['status']=='recuperada':return False
    if state['status']=='confirmada' and not incluir_confirmada:return False
    conflicts=[]
    for row in reversed(state['files']):
        target=_safe(root,row['path']);current=_hash(target)
        if current==row['before']:continue
        if current!=row['after']:
            conflicts.append(row['path']);continue
        if row['before'] is None:
            target.unlink()  # New file created by this transaction, hash checked above.
        else:
            backup=folder/row['backup'];data=backup.read_bytes()
            if digest(data)!=row['before']:raise ValueError('Respaldo alterado: '+row['path'])
            _atomic(target,data,row['mode'])
    state['status']='conflicto' if conflicts else 'recuperada';state['conflicts']=conflicts;_journal(folder,state)
    if conflicts:raise RuntimeError('Archivos cambiaron fuera de la transacción: '+', '.join(conflicts))
    return True

def aplicar(root,payloads,journal_dir,expected=None,fail_after=None):
    root=Path(root).resolve();folder=Path(journal_dir)
    if (folder/'journal.json').exists():raise ValueError('Usa un journal nuevo por transacción')
    records=[]
    for relative,data in payloads.items():
        if not isinstance(data,bytes):raise TypeError('El contenido debe ser bytes')
        target=_safe(root,relative)
        if target.exists() and not target.is_file():raise ValueError('El destino no es archivo')
        before=_hash(target)
        if expected is not None and (relative not in expected or before!=expected[relative]):raise ValueError('Cambio concurrente: '+relative)
        records.append(dict(path=relative,before=before,after=digest(data),mode=target.stat().st_mode&0o777 if target.exists() else 0o644,backup=None))
    folder.mkdir(parents=True,exist_ok=True)
    state={'root':str(root),'status':'preparada','files':records}
    for i,row in enumerate(records):
        if row['before'] is not None:
            row['backup']=str(i)+'.original';_atomic(folder/row['backup'],_safe(root,row['path']).read_bytes())
    _journal(folder,state)
    try:
        for index,row in enumerate(records,1):
            target=_safe(root,row['path'])
            if _hash(target)!=row['before']:raise ValueError('Cambio concurrente antes de escribir: '+row['path'])
            row['intent']=True;_journal(folder,state)
            _atomic(target,payloads[row['path']],row['mode'])
            if _hash(target)!=row['after']:raise RuntimeError('Verificación de escritura falló: '+row['path'])
            if fail_after is not None and index>=fail_after:raise RuntimeError('Fallo inyectado para probar recuperación')
        state['status']='confirmada';_journal(folder,state)
    except BaseException:
        recuperar(root,folder)
        raise
    return state
