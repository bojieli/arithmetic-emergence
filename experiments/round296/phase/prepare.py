from correction import *
r=json.loads(Path('original.json').read_text())[0]
inp=Path('original.txt').read_text().splitlines()[0].split()
out=[];lines=[]
for i,(g,keep) in enumerate([(.32,1),(.32,0),(.32,-1),(0.,1)]):
    a=inp.copy();a[1]=str(i);a[4]=str(g);a.insert(5,str(keep))
    lines.append(' '.join(a))
    w=dict(r,gamma=g)
    frequencies=[m.eig(2*m.pi*v[0]/r['N'],32,1)[0] for v in r['modes'][:3]]
    c=test(w,keep)
    out.append(dict(i=i,gamma=g,keep=keep,theta=frequencies,correction=c,horizon=r['horizon'],periods=r['periods'],levels=[.25,.50,.75,1,1.25,1.5,1.75,2,2.5,3,1,2]))
Path('schedule.json').write_text(json.dumps(out,indent=2)+'\n')
Path('inputs.txt').write_text('\n'.join(lines)+'\n')
