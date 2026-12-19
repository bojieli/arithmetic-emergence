import os,gzip,json,hashlib
from pathlib import Path
from design import jobs
folder=Path('portable')
archive={}
for j in (0,1):
    for name,c in jobs(j).items():
        for ext in (['.txt','.json'] if c['gamma'] else ['.txt','.json','.spec','.ball']):
            archive[name+ext]=Path(name+ext).read_text()
(folder/'primary.gz').write_bytes(gzip.compress(json.dumps(archive).encode(),mtime=0))
files=sorted(p for p in folder.iterdir() if p.suffix in ('.py','.gz','.inc','.sh','.cpp','.cu') or p.name=='protocol.md')
(folder/'archive.sha256').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n' for p in files))
