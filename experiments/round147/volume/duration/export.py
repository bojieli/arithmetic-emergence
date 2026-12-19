from pathlib import Path
import shutil
t=Path('trial.py').read_text()
s='''"""Recompute the given radial witness using only Python's standard library."""
from math import pi,cos,sin,sqrt,hypot,fsum,tau
from pathlib import Path
import json
from cmath import exp
'''+'K0='+Path('../design.py').read_text().split('K0=',1)[1].split('def config')[0].replace('log(A)','__import__("math").log(A)')+t[t.index('def leg'):t.index('def bes')]
t=Path('radial.py').read_text()
s+=t[t.index('cut=tau'):t.index('def setup')]+t[t.index('def extension'):t.index('def lattice')]+t[t.index('def check'):t.index("if __name__")]
t=Path('bound.py').read_text()
s+=t[t.index('def J'):t.index("if __name__")]
s+=Path('portable.inc').read_text()
Path('portable/verify.py').write_text(s)
for p in ['recipe.json','protocol.md','matched.md','test.json','match.json','test.log','match.log']:
    shutil.copy(p,'portable/'+p)
