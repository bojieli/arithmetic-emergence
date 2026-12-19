from decimal import Decimal as D,localcontext
import json
from pathlib import Path
def edge(prec):
    with localcontext() as ctx:
        ctx.prec=prec
        cert=json.loads((Path(__file__).resolve().parents[2]/'round69/extension/results.json').read_text())['certificate']
        u=[D(x)/cert['scale'] for x in cert['q_numerators']]
        m=len(u)
        N=2*(m-1)
        def gauss(A):
            pivots=[]
            for i,r in enumerate(A):
                pivots.append(r[i])
                for j in range(i+1,min(i+6,len(A))):
                    if A[j][i]:
                        y=A[j][i]/r[i]
                        for k in range(i,i+6):
                            if k>=len(A):break
                            A[j][k]-=y*r[k]
                        if len(r)>len(A):A[j][-1]-=y*r[-1]
            return pivots
        for _ in range(4):
            jac=[]
            for i,x in enumerate(u):
                row=[D(0)]*(m+1)
                row[i]=D('.2')
                row[-1]=x/5
                for s in (1,-1,5,-5):
                    j=(i+s)%N;j=min(j,N-j)
                    w=D('.25') if abs(s)==1 else D(1)
                    v=w*(u[j]-x).exp()
                    row[-1]+=v-w
                    row[i]-=v;row[j]+=v
                jac.append(row)
            gauss(jac)
            delta=[D(0)]*m
            for i in reversed(range(m)):
                delta[i]=(jac[i][-1]-sum(x*y for x,y in zip(jac[i][i+1:],delta[i+1:])))/jac[i][i]
            u=[a-b for a,b in zip(u,delta)]
        def count(d,trial=False):
            rows=[]
            for i in range(1,m-1):
                row=[D(0)]*(m-2)
                row[i-1]=D('2.3')-u[i]/5-d
                for s in (1,-1,5,-5):
                    j=(i+s)%N
                    if j==0 or j==m-1:continue
                    w=D('.25') if abs(s)==1 else D(1)
                    row[min(j,N-j)-1]-=w if j<m else -w
                rows.append(row)
            if trial:
                for j,row in enumerate(rows):row.append(D(j==0))
                gauss(rows)
                vals=[D(0)]*len(rows)
                for i in reversed(range(len(rows))):
                    vals[i]=(rows[i][-1]-sum(x*y for x,y in zip(rows[i][i+1:],vals[i+1:])))/rows[i][i]
                return [0]+[round(10**45*v/max(map(abs,vals))) for v in vals]+[0]
            return sum(v<0 for v in gauss(rows))
        a,b=D('-1e-10'),D('1e-10')
        for _ in range(155):
            c=(a+b)/2
            if count(c):b=c
            else:a=c
        answer=dict(digits=prec,offset=str(c),last_correction=str(max(map(abs,delta))))
        if prec>=65:
            from certificate import certify
            u0=[round(v*10**48) for v in u]
            proof=certify(u0)
            v=count(D(0),True)
            v=v+[-x for x in v[-2:0:-1]]
            den=sum(x*x for x in v)
            S=10**48
            # Upper bound for 20*S*<v,(L-.2)v> on exact root.
            num=sum(5*S*(v[i-1]-x)**2+20*S*(v[i-5]-x)**2-4*(u0[min(i,N-i)]-10**6+S)*x*x for i,x in enumerate(v))
            assert num<0
            answer.update(proof=proof,odd_vector=v,bound=num/(20*S*den))
        return answer
if __name__=='__main__':print(edge(65))
