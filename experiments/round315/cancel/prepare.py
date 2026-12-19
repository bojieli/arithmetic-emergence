from scale import *
def pack(z):return [z.real,z.imag]
for n in (32,48,60):
    r,t,p,*_=get(n);cases=[]
    for d in [-.2,-.75,-1.5]:
        a,b,z,z0,s,h=design(n,d)
        for name,w in [('null',z),('plus',-z),('quarter',1j*z),('frozen',z0)]:
            cases.append(dict(name=name,D=d,mix=[a,b,*pack(w)],prediction=pack(s+h*w.conjugate()),ref=pack(2*s)))
    Path(f'schedule{n}.json').write_text(json.dumps(cases,indent=2)+'\n')
    out=[]
    for i,(g,M) in enumerate([(.32,1),(0.,1),(.32,0),(.32,-1)]):
        out.append(' '.join(map(str,[r['horizon'],i,n,r['N'],g,M]+sum(r['modes'],[])+sum([u['mix'] for u in cases],[]))))
    Path('inputs%d.txt'%n).write_text('\n'.join(out)+'\n')
