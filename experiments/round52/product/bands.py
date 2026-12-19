"""Lowest r=1 magnetic branch of the linear kinetic energy."""
from gpu import harper
from math import tau,cos
from cmath import exp
def solve(A,b):
    A=[row+[x] for row,x in zip(A,b)]
    for i in range(5):
        j=max(range(i,5),key=lambda j:abs(A[j][i]))
        A[i],A[j]=A[j],A[i]
        a=A[i][i];A[i]=[x/a for x in A[i]]
        for j in range(5):
            if j==i:continue
            c=A[j][i];A[j]=[y-c*x for x,y in zip(A[i],A[j])]
    return [row[-1] for row in A]
def constants():
    lam,*g=harper()
    norm=sum(x*x for x in g)
    A=sum(g[i]*g[(i+1)%5] for i in range(5))/norm
    b=[g[(i+1)%5]-g[i-1] for i in range(5)]
    M=[[(4-2*cos(tau*i/5)-lam)*(i==j)-int((j-i)%5 in (1,4))+g[i]*g[j]/norm for j in range(5)] for i in range(5)]
    x=solve(M,b);S=sum(y*z for y,z in zip(b,x))/norm
    return A,S
def numerical(k,L,K,h):
    g=[1.]*5
    for _ in range(160):
        # Dominant eigenvector of 11I minus the desired kinetic matrix
        out=[]
        for i in range(5):
            u=11*g[i]
            for d,c in ((1,K),(L,1.)):
                phi=exp(1j*k*d*h)
                u-=c*((4-2*cos(tau*i*d/5))*g[i]-phi*g[(i+d)%5]-phi.conjugate()*g[(i-d)%5])
            out.append(u)
        norm=sum(abs(x)**2 for x in out)**.5
        g=[x/norm for x in out]
    return 11-norm
def result():
    A,S=constants()
    out=[]
    for L,K,h in ((5,.25,.2),(5,0,.2),(4,.25,.2),(4,.25,.25),(4,0,.2),(1,0,.2)):
        neutral=(L*L+K)*h*h
        if L==5:cx=(25+K*(A-S))*h*h
        elif L==4:cx=h*h*((K+16)*A-(K-4)**2/(1+K)*S)
        else:cx=h*h*(A-S)
        val=numerical(0,L,K,h)
        check=lambda k:(numerical(k,L,K,h)-val)/(k*k)
        num=(4*check(.005)-check(.01))/3
        assert abs(cx-num)<1e-7,(L,K,h,cx,num)
        out.append(dict(stride=L,nearest=K,h=h,gap_squared=val,neutral_c2=neutral,tag_W_c2=neutral,tag_X_c2=cx,
                        numerical_X_c2=num,X_W_squared_ratio=cx/neutral))
    return dict(A=A,S=S,rows=out)
if __name__=='__main__':
    from pprint import pprint
    pprint(result())
