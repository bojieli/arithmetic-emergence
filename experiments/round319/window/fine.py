from run import *
obs=load('raw.txt');new=load('fine.txt')
assert len(new)==12*(1+6*201)
overlap=set(obs)&set(new)
print('overlap',len(overlap),max(abs(a-b) for key in overlap for a,b in zip(obs[key],new[key])))
rows=json.loads(Path('results.json').read_text());plan=json.loads(Path('schedule32.json').read_text());brackets=json.loads(Path('brackets.json').read_text())
r,t,p,*_=get(32);out=[]
for b in brackets:
    j=b['j'];den=complex(*plan[j]['ref'])
    def mag(u):
        x,y,h,k=new[j,u][12:16]
        return abs((complex(h,k)-p.conjugate()*complex(x,y))/(p-p.conjugate())/den)
    hits=[]
    for a,z in [b['left'],b['right']]:
        keep=[mag(q)<.001 for q in range(a,z+1)]
        changes=[q for q in range(a+1,z+1) if keep[q-a]!=keep[q-a-1]]
        assert len(changes)==1
        hits.append(changes[0])
    length=hits[1]-hits[0];ref=rows[j]['predwidth']
    v=dict(j=j,first=hits[0],last=hits[1]-1,width=length,forecast=ref[2],relative=length/ref[2]-1,
           begin_shift=hits[0]-ref[0],end_shift=hits[1]-ref[1])
    print(v);out.append(v)
Path('fine.json').write_text(json.dumps(out,indent=2)+'\n')
