from analyze import *
for s,t in zip(Path('d.1.dat').read_text().splitlines(),Path('dextra.dat').read_text().splitlines(),strict=True):
 a,b=s.split(),t.split()
 assert a[:4]==b[:4] and a[12:]==b[4:8]
from contextlib import redirect_stdout
from io import StringIO
with redirect_stdout(StringIO()):out=study('extra')
out['obs']={('pde' if name=='pde' else str(4*int(name.rstrip('c')))+('c' if name.endswith('c') else '')):v for name,v in out['obs'].items()}
Path('extra.json').write_text(json.dumps(out,indent=1))
print('1024 point quadrature',out['obs']['1024']['base'])
