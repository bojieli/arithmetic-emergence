import model as m,math,cmath,random,json
m.dim=3
N=61440;n=32;step=math.tau/N;q=4
def Q(k):
    a,b,c,d=m.transfer(k*step,n,1)
    t,p,X=m.eig(k*step,n,1)
    return -t*math.sin(t)/(2*(.2/n)**2*b)
def tones(start):return [start+24*j+((j*7)%5) for j in range(16)]
def norm(start):return sum(Q(k+offset) for k in tones(start) for offset in (0,q))
def cases():
    for i,(start,g,A,on) in enumerate([(128,.32,1,1),(1920,.32,1,1),(128,.32,.5,1),(128,.16,1,1),(128,0,1,1),(128,.32,1,0),(128,.32,2,1),(1920,.32,2,1)]):
        for b in range(8 if i<4 else 2):
            rng=random.Random(78811+b)
            phases=[rng.uniform(-math.pi,math.pi) for _ in range(16)]
            amp=A*1.e-6*math.sqrt(norm(128)/norm(start))
            rows=[]
            for r in range(12):
                delta=[r*math.pi/2 if r<2 else rng.uniform(-math.pi,math.pi) for j in range(16)]
                modes=[]
                for j,k in enumerate(tones(start)):
                    for l,phi in [(k,phases[j]),(k+q,phases[j]+delta[j])]:
                        x=amp*cmath.exp(1j*phi)
                        if not on and l!=k:x=0j
                        p=m.eig(l*step,n,1)[1]*x
                        modes.append([l,x.real,x.imag,p.real,p.imag])
                rows.append(modes)
            yield dict(case=i,batch=b,start=start,gamma=g,amp=amp,rows=rows)
if __name__=='__main__':
    plans=list(cases())
    json.dump(plans,open('plan.json','w'))
    with open('inputs.txt','w') as out:
        for j,d in enumerate(plans):
            data=[32768,j,n,N,d['gamma']]
            for row in d['rows']:
                for w in row:data.extend(w)
            print(*data,file=out)
