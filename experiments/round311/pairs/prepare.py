from coefficients import *
for n in [32,48,60]:
    r,t,p,S,ds,H,dh=get(n)
    out=[]
    for i,(g,M) in enumerate([(.32,1),(0.,1),(.32,0),(.32,-1)]):
        out.append(' '.join(map(str,[r['horizon'],i,n,r['N'],g,M]+sum(r['modes'],[]))))
    Path('inputs%d.txt'%n).write_text('\n'.join(out)+'\n')
