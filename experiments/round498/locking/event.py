import random,sys
sys.path.insert(0,'../../round349/causal')
from order import plain,graph,N,points,T,core,coefs
class Actor:
    __slots__='read','write','op','inbox'
    def __init__(self,read,write,op,inbox):
        self.read,self.write,self.op,self.inbox=read,write,op,inbox
    def fire(self):
        # All identifiers here are local ports. No clock or phase argument.
        buf=self.inbox
        if any(buf[k] is None for k,c in self.read):return None
        if any(buf[k] is not None for k in self.write):return None
        packet=self.op(buf,self.read)
        for k,c in self.read:buf[k]=None
        for k in self.write:buf[k]=packet
        return packet
def operation(c,g):
    # Compile each operator once. Extra local fields are only required on the central port.
    def op(buf,read):
        x,v,acc,_=buf[read[0][0]]
        val=sum(w*buf[k][3] for k,w in read)
        acc+=c*val
        if g is None:return (x,v,acc,val)
        u=g*x-v-.04*acc
        return (u,x,0.,u)
    return op
def wire(rows,x,v):
    inbox=[];ins=[[] for _ in range(16*N)];outs=[[] for _ in ins]
    for a in range(16):
        for i,row in enumerate(rows):
            assert row[0][0]==i
            for j,w in row:
                k=len(inbox);inbox.append(None)
                ins[a*N+i].append((k,w))
                outs[((a-1)%16)*N+j].append(k)
    actors=[]
    for a in range(16):
        op=operation(coefs[a%4],core.G[a//4] if a%4==3 else None)
        for i in range(N):
            j=a*N+i
            actors.append(Actor(ins[j],outs[j],op,inbox))
    loaders=[Actor([],outs[15*N+i],lambda b,r,i=i:(x[i],v[i],0.,x[i]),inbox)for i in range(N)]
    return actors,loaders
def trial(rows,x,v,ref,seed,style):
    actors,loaders=wire(rows,x,v)
    rng=random.Random(seed)
    # Only the observer knows this schedule, goal, stage index or firing counts.
    ids=list(range(len(actors)));counts=[0]*len(actors);tried=done=0;goal=T*N;err=0.;delay=0
    if style==0:
        for init in loaders:assert init.fire()
    for sweep in range(3000):
        if style==1:
            if sweep==0:rng.shuffle(loaders)
            for init in loaders[5*sweep:5*(sweep+1)]:assert init.fire()
        if style==2:
            if sweep==0:
                for init in loaders[1:]:assert init.fire()
            if sweep==75:
                delay=sum(counts)
                assert loaders[0].fire()
        if style==2:ids.reverse()
        else:rng.shuffle(ids)
        for j in ids:
            if style==1 and j%11==0 and rng.random()<.8:continue
            tried+=1
            packet=actors[j].fire()
            if packet is None:continue
            counts[j]+=1
            i=j%N;a=j//N
            if a%4==3:
                t=(counts[j]-1)*4+a//4
                if t<T:
                    err=max(err,abs(packet[0]-ref[t][i]))
                    done+=1
            if done==goal:
                assert err==0
                return tried,done,err,delay,max(counts)-min(counts)
    raise RuntimeError('stall')
def phase(rows,x,v):
    ref=[plain(rows,x,v,k) for k in range(4)]
    for k in range(4):
        for j in range(k):
            diffs=[max(abs(a-b) for a,b in zip(A,B)) for A,B in zip(ref[k][:2],ref[j][:2])]
            print('phase',k,j,*diffs)
            assert max(diffs)>1e-6
    # Paired fields are compatible with all phases by local inversion of any one previous tick.
    from order import P
    pv=P(rows,v);e=0.
    for k in range(4):
        prev=[core.G[k-1]*a-b-.04*c for a,b,c in zip(v,x,pv)]
        back=plain(rows,v,prev,k-1)[0]
        e=max(e,max(abs(a-b)for a,b in zip(x,back)))
    print('inverse',e)
    assert e<1e-12
if __name__=='__main__':
    rng=random.Random(349)
    field=lambda:[complex(rng.uniform(-1,1),rng.uniform(-1,1)) for _ in range(N)]
    x,v=field(),field()
    for n in (1,4):
        for i,p in enumerate((points[0],points[1],points[3])):
            rows=[list(w.items()) for w in graph(n,p)]
            if n==1 and i==0:phase(rows,x,v)
            ref=plain(rows,x,v)
            for style in range(3):
                print('trial',n,i,style,*trial(rows,x,v,ref,349+i,style),flush=True)
