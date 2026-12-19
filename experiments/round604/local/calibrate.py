from archive import *
from dev import cases
def corrections(m):
    data=np.load('../compact/dev.npz')['raw']
    labels=json.load(open('../compact/prior563.json'))['cases']
    other=np.load('../compact/archive.npz')['raw']
    extra=json.load(open('../compact/archive.json'))['cases']
    out=[]
    for X,items,D in [(data,labels,260),(other[:,:,:5],extra[:5],290)]:
        dif=[]
        for i,q in enumerate(items):
            L,R=[complex(*q[k]) for k in ('left','right')]
            pred=np.einsum('i,itjk,k->tj',m.weights(D),m.T,features((L+R)/2,(R-L)/2))
            dif.append(X[...,i]-pred)
        diff=np.mean(dif,axis=0)
        diff[:,0]=diff[:,2]
        out.append(diff)
    for i,D in enumerate(m.Ds):
        a=(D-260)/30
        m.T[i,:,:,0]+=(1-a)*out[0]+a*out[1]
    return m
def cal_pred(m,x):
    for tag in ('three','axial','single'):
        M=subsets[tag]
        t,D,g,margin=profile(m,x,M)
        for j in (0,1,2,3,4):
            yield f'cal{tag}{j}',(D,*m.inputs(m.context(x,M,t,j),D,g,1),t+400,g,margin)
        if tag=='single':
            yield 'calsinglePhase',(D,*adaptive(m,x,M,t,D,g,0,1),t+400,g,margin)
if __name__=='__main__':
    m=corrections(Model(tuple(int(d) for d in sys.argv[1:]) or (260,270,280,290)))
    s={}
    for x,t,L,R,g,D in list(archive())[5:]:
        for tag,(d,l,r,b,y,i,h,margin) in cal_pred(m,x):
            s.setdefault(tag,[]).append([abs(i-t-400),d-D,h/g-1,max(abs(l-L),abs(r-R)),margin])
    for tag,a in s.items():
        e=abs(np.array(a))
        print(tag,'max t D g A',*e.max(axis=0)[:4],'margin min',min(e[:,4]),'hits',sum(np.all(e[:,:4]<[1,1,.01,.02],axis=1)))
