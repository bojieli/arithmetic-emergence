import run,tempfile
from pathlib import Path
f=next(Path('.').glob('tmp*/samples.txt'),Path('samples.txt'))
L=f.read_text().splitlines(True)
if L and not L[-1].endswith('\n'):L.pop()
with tempfile.TemporaryDirectory() as d:
    q=Path(d)/'q';q.write_text(''.join(L[:len(L)//25*25]));D=run.load(q)
for k,V in D.items():
    t=run.assess(k,V)
    print(k,*(round(t['samples'][j][f],5) for j in (12,24) for f in ('gain','relative')),round(t['drift'],5))
