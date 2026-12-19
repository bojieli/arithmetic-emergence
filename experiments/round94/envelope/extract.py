from pathlib import Path
import json
phase=json.loads(Path('../../round93/phase/results.json').read_text())
out=[]
for x in phase:
    folder={87:'matter',88:'focus',90:'persistence'}[x['n']]
    p=Path(f"../../round{x['n']}/{folder}")
    f=p/f"packet{x['i']}.txt"
    r=[list(map(float,s.split())) for s in f.read_text().splitlines()]
    widths=[((r[-1][k]/r[-1][16])/(r[0][k]/r[0][16]))**.5 for k in (18,21)]
    out.append(dict(n=x['n'],i=x['i'],rad=widths[0],ax=widths[1],phase=x['linear_residual']))
Path('observed.json').write_text(json.dumps(out,indent=1)+'\n')
