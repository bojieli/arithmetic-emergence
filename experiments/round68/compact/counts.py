"""Predict counts independently by summing perimeters and complete transverse cycles."""
import functools,math,json
from pathlib import Path
from routes import table
from planner import rectangles
from run import load
T=table()
@functools.lru_cache(None)
def directions(n,t):
    S=T[((n+2)*10+t)*25:((n+2)*10+t+1)*25]
    offsets=[]
    for p in range(25):
        if S[p]<=2:offsets.append(S[p]);continue
        y,z=divmod(p,5);a,b=y,z;Y=[];Z=[]
        for _ in range(25):
            h=S[5*(y%5)+z%5]
            y+=(h==4)-(h==3);z+=(h==6)-(h==5)
            Y.append(y-a);Z.append(z-b)
            if (y,z)==(a,b):break
        assert (y,z)==(a,b)
        offsets.append((min(Y),max(Y),min(Z),max(Z)))
    return offsets
@functools.lru_cache(None)
def layer(n,t,R,Y,Z):
    S=directions(n,t)
    total=outside=squared=largest=0
    for z in range(-R,R+1):
        for side,d,outer,A,h in rectangles(n,t,R,Y,(z+Z)%5):
            perimeter=4*A+2*(outer-d)
            paired=outer<=R
            total+=perimeter;outside+=perimeter-(2*R+1)*(1+int(paired))
            squared=max(squared,A*A+outer*outer+z*z);largest=max(largest,A)
    for y in range(-R,R+1):
        d=abs(y);A=2*R+1-d
        for z in range(-R,R+1):
            h=S[5*((y+Y)%5)+(z+Z)%5]
            if not h:continue
            if isinstance(h,int):continue
            else:
                u,v,q,r=h
                if -R<=y+u and y+v<=R and -R<=z+q and z+r<=R:
                    total+=2*R+1
                    squared=max(squared,R*R+y*y+z*z);largest=max(largest,R)
    return outside,largest,squared,total
def combine(x,y):
    return x[0]+y[0],max(x[1],y[1]),max(x[2],y[2]),x[3]+y[3]
def counts(axis,a,b,mode):
    R=mode//100;out=(0,0,0,0);results={0:out}
    for tick in range(300):
        op,stage=divmod(tick-50,15)
        if 0<=op<12 and stage<10:
            k=op%4;n=(a,b,-a,-b)[k]
            j=(op//4+1+k%2)%3
            c=[math.floor(.35*(50+15*op)*.2*((1/math.sqrt(3)) if axis==3 else float(i==axis))/.2+.5) for i in range(3)]
            if n:out=combine(out,layer(n,stage,R,c[(j+1)%3]%5,c[(j+2)%3]%5))
        if (tick+1)%50==0 or tick+1==215:results[(tick+1)//5]=out
    return results
def check(data):
    N=0
    for key,rows in data.items():
        expected=counts(*key)
        for r in rows:
            assert tuple(r[40:44])==expected[r[4]],(key,r[4],tuple(r[40:44]),expected[r[4]])
            N+=1
    return N
if __name__=='__main__':
    N=check(load('samples.txt'))
    result=dict(rows=N,matching_integer_columns=4*N)
    print(result)
    Path('counts.json').write_text(json.dumps(result,indent=1)+'\n')
