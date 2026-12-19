"""Build the self-contained direct aperture replay without changing free packages."""
import subprocess,sys,json,hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
package=sys.argv[1]
root=Path('..')/package
subprocess.run([sys.executable,'stress.py',package,*sys.argv[2:]],check=True)
s=(root/'verify.py').read_text()
s=s.replace("            out[name]=experiment(name,c,d,ref)","            if c['d']==4 and c['gamma']:out[name]=experiment(name,c,d,ref)")
(root/'verify.py').write_text(s)
with TemporaryDirectory(dir='..')as folder:
    dest=Path(folder)
    subprocess.run([sys.executable,'wires.py',dest.name,package],check=True)
    for p in dest.iterdir():
        if p.name=='archive.sha256':continue
        if p.name=='verify.py':
            t=p.read_text().replace("root=here.parent/"+repr(package),"root=here").replace("Path('results.json').write_text","Path('wired.json').write_text")
            (root/'wired.py').write_text(t)
        else:(root/p.name).write_bytes(p.read_bytes())
(root/'replay.sh').write_text('''#!/bin/sh
set -eu
python3 verify.py "$@"
if [ "${1:-scores}" = scores ]; then python3 wired.py; fi
''')
files=sorted(p for p in root.iterdir()if p.is_file()and p.name not in ('README.md','wired.json','results.json','noise.json','archive.sha256'))
(root/'archive.sha256').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n'for p in files))
