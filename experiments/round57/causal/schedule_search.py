"""Optional search only. Static result checks do not depend on python-sat."""
import itertools,json
from collections import defaultdict
from pathlib import Path
from pysat.solvers import Solver
from search import pools
from symmetric import verify
def solve():
    solver=Solver(name='cadical195')
    P=pools(2,9)
    var=0
    def allocate():
        nonlocal var
        var+=1
        return var
    def exactly(lits):
        solver.add_clause(lits)
        for i,j in itertools.combinations(lits,2):solver.add_clause([-i,-j])
    choices={};slot=defaultdict(list)
    for i,paths in enumerate(P):
        y,z=divmod(i,5)
        options={};support=defaultdict(list);bytime=defaultdict(list);codes=[]
        for path,letters in paths.items():
            p=allocate();choices[p]=(i,letters);codes.append(p)
            for t,(a,b) in enumerate(path[:-1]):
                key=t,(a+y)%5,(b+z)%5
                if key not in options:
                    h=allocate();options[key]=h;slot[key].append(h);bytime[t].append(h)
                h=options[key];solver.add_clause([-p,h]);support[h].append(p)
        for lit,ps in support.items():solver.add_clause([-lit]+ps)
        solver.add_clause(codes)
        for hs in bytime.values():exactly(hs)
    assert len(slot)==200
    for hs in slot.values():exactly(hs)
    print(var,solver.nof_clauses(),flush=True)
    solver.conf_budget(800000)
    ok=solver.solve_limited();print(ok,solver.accum_stats(),flush=True)
    if ok:
        paths=[None]*25
        for v in solver.get_model():
            if v in choices:
                i,l=choices[v];paths[i]=l
        verify(2,paths)
        Path('double9.json').write_text(json.dumps(paths,indent=1)+'\n')
        print(paths)
if __name__=='__main__':solve()
