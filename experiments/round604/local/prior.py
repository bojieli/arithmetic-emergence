from archive import *
def corrected(m,gap=None):
    # Reflection-equivariant waveform residual on the disclosed archive.
    residual=[]
    design=[]
    for name,j in [('dev','prior563'),('archive','archive')]:
        X=np.load(f'../compact/{name}.npz')['raw']
        labels=json.load(open(f'../compact/{j}.json'))['cases']
        for i,q in enumerate(labels):
            if gap==(name,i): continue
            D=q.get('distance',260)
            L,R=[complex(*q[k]) for k in ('left','right')]
            f=features((L+R)/2,(R-L)/2)
            pred=np.einsum('i,itjk,k->tj',m.weights(D),m.T,f)
            z=X[...,i]-pred
            ex=np.r_[f[:3],f[9:11]]
            for a in [1,-1]:
                v=ex*[1,1,1,a,a]
                design.append(np.r_[v,v*(D-275)/15])
                residual.append(z[:,[2,1,0,3]] if a==-1 else z)
    F=np.linalg.lstsq(design,np.array(residual).reshape(len(design),-1),rcond=None)[0].reshape(2,5,481,4)
    from copy import deepcopy
    n=deepcopy(m)
    for i,D in enumerate(m.Ds):
        n.T[i][:,:,[0,1,2,9,10]]+=(F[0]+F[1]*(D-275)/15).transpose(1,2,0)
    return n
def extra(m,x):
    for tag in ['three','axial','single']:
        M=subsets[tag]
        t,D,g,margin=profile(m,x,M)
        for j in [1,3]:
            yield f'prior{tag}{j}',(D,*m.inputs(m.context(x,M,t,j),D,g,1),400+t,g,margin)
        if tag=='single':
            yield 'priorsinglePhase',(D,*adaptive(m,x,M,t,D,g,0,1),400+t,g,margin)
if __name__=='__main__':
    m=Model(tuple(int(d) for d in sys.argv[1:]) or (260,270,280,290))
    s={}
    for ix,(x,t,L,R,g,D) in enumerate(archive()):
        n=corrected(m,('archive',ix))
        for tag,(d,l,r,b,y,i,h,ratio) in extra(n,x):
            s.setdefault(tag,[]).append([i-400-t,d-D,h/g-1,max(abs(l-L),abs(r-R))])
    for tag,a in s.items():
        e=abs(np.array(a))
        print(tag,'max t D g A',*np.round(e.max(axis=0),5),'hits',sum(np.all(e<[1,1,.01,.02],axis=1)))
