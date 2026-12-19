"""Blind scalar-vector decoder with separate exhaustive evaluator."""
from pathlib import Path
import hashlib,random,tempfile,subprocess,json
from collections import Counter
home=Path(__file__).resolve().parent
def decode(x,ref):
    def peak(u):
        p=sorted(range(len(u)),key=lambda i:-u[i])
        return p[0] if u[p[0]]-u[p[1]]>1e-12 else None
    i,j=peak(x),peak(ref)
    return (i-j)%len(x) if i!=None and j!=None else None
def test(p,q,rule):
    data=subprocess.check_output([exe],input=f'{p} {q} {rule}\n',text=True)
    items={}
    for line in data.splitlines():
        x=line.split()
        o,s,a,b=map(int,x[:4])
        items[o,s,a,b]=[list(map(float,x[4+i::5])) for i in range(5)]
    keys=list(items);assert len(keys)==p**4
    random.Random(539).shuffle(keys)
    pairs=[];targets=[]
    for j in keys:
        o,s,a,b=j
        query=items[j];ref=items[o,s,0,b]
        pairs.append(list(zip(query,ref))+[(query[0],items[o,(s+1)%p,0,b][0])])
        targets.append((a*b%p,b))
    # No row key, coordinates, timing, law name or target passed into decode.
    guesses=[[decode(x,y) for x,y in row] for row in pairs]
    out=dict(p=p,stride=q,rule=rule)
    for k,name in enumerate(('all','box','small','raw','B_only','bad_reference')):
        by_b={b:[0,0,0] for b in range(-(p//2),p//2+1)}
        for g,(a,b) in zip(guesses,targets):
            by_b[b][0 if g[k]==a else 2 if g[k] is None else 1]+=1
        out[name]=[sum(c) for c in zip(*by_b.values())]
        if k<3:out[name+'_by_b']=by_b
    gaps=[];peaks=[]
    for row in pairs:
        x=sorted(row[0][0])
        gaps.append(x[-1]-x[-2]);peaks.append(x[-1])
    out.update(gap=[min(gaps),max(gaps)],peaks=[min(peaks),max(peaks)],
               sample=[dict(key=j,vectors=items[j]) for j in keys[:3]])
    print(p,q,rule,out['all'],out['box'],out['small'],out['raw'],out['gap'],flush=True)
    assert sum(out['all'])==p**4
    if rule in ('revised','original'):
        assert out['all'][0]==p**4 and out['box'][0]==p**4 and out['bad_reference'][1]==p**4
    return out
def main():
    assert hashlib.sha256((home/'protocol.md').read_bytes()).hexdigest()==(home/'protocol.sha256').read_text().split()[0]
    run=[(p,p,k) for p in (5,7) for k in ('original','revised','flat','long','linear','delay','early','late')]
    run.extend([(7,5,'revised'),(7,5,'ordinary')])
    return [test(*k) for k in run]
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as td:
        exe=str(Path(td)/'wave')
        subprocess.run(['c++','-O3','-std=c++17',str(home/'wave.cpp'),'-o',exe],check=True)
        out=main()
    (home/'results.json').write_text(json.dumps(out,indent=1)+'\n')
