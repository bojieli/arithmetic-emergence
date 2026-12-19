"""Fixed charge logarithmic rotor clocks in a prescribed static metric."""
import math as m,json
from pathlib import Path
alpha=.1
def solve(n,r,L,box=24):
    h=1/n
    a=alpha
    C=1+(2*n*n*m.sin(m.pi*r/(12*n*n)))**2
    w=m.sqrt(C+3*a)
    target=w*m.sqrt(m.pi/a)
    J=box*n
    xs=[h*j for j in range(J+1)]
    F=[m.exp(-a*x*x/2) for x in xs]
    F[-1]=0.
    def lap(x):return 1 if L==-1 else .8 if L==0 else .8+.2*m.tanh(x/L)**2
    N=[lap(x) for x in xs]
    W=[lap(x+.5*h) for x in xs]
    q=[h*(1 if j else .5)*2/N[j] for j in range(J)]
    omega=w*N[0]
    for it in range(30):
        B=[];D=[];R=[];M=[]
        I=m.fsum(q[j]*F[j]**2 for j in range(J))
        for j in range(J):
            y=F[j]
            b=-W[j]*n*n
            c=-W[j-1]*n*n if j else b
            pot=N[j]*(C+2*a-a*m.log(max(y*y,1e-200)))-omega**2/N[j]
            D.append(pot-2*a*N[j]-b-c)
            R.append(-pot*y-b*(F[j+1]-y)-c*(F[j-1 if j else 1]-y))
            M.append(2*omega*y/N[j])
            B.append(b if j else b*2)
            if j:
                t=c/D[j-1]
                D[j]-=t*B[j-1];R[j]-=t*R[j-1];M[j]-=t*M[j-1]
        for j in reversed(range(J)):
            R[j]=(R[j]-(B[j]*R[j+1] if j+1<J else 0))/D[j]
            M[j]=(M[j]-(B[j]*M[j+1] if j+1<J else 0))/D[j]
        def dot(g):return 2*omega*m.fsum(q[j]*F[j]*g[j] for j in range(J))
        dw=(target-omega*I-dot(R))/(I+dot(M))
        dF=[x+y*dw for x,y in zip(R,M)]
        if max(map(abs,dF))<2e-12 and abs(dw)<2e-12:break
        for j in range(J):F[j]+=dF[j]
        omega+=dw
    else:raise ValueError((n,r,L))
    assert min(F)>-1.e-11 and abs(omega*I-target)<1.e-9
    res=max(abs((W[j]*(F[j+1]-F[j])+(W[j-1] if j else W[0])*(F[j-1 if j else 1]-F[j]))*n*n-
               (N[j]*(C+2*a-a*m.log(max(F[j]**2,1e-200)))-omega**2/N[j])*F[j]) for j in range(J))
    rms=m.sqrt(m.fsum(x*x*t*y*y for x,t,y in zip(xs,q,F))/I)
    diag=dict(n=n,r=r,L=L,box=box,C=C,charge=omega*I,frequency=omega,omega_flat=w,width=rms,amplitude=F[0],residual=res,iterations=it)
    if L>0:diag['predicted_leading_shift']=.2/(2*a*L*L)*(2*w*w+a)/(2*w*w-a)
    return diag,F,W,N
import os,subprocess,tempfile
src=r"""
#include <iostream>
#include <vector>
#include <cmath>
#include <complex>
#include <iomanip>
using namespace std;
using Z=complex<double>;
int main(){
    int n,J,sub;
    double C,Q,a;
    cout<<setprecision(17);
    while(cin>>n>>J>>C>>Q>>a>>sub){
        vector<double>N(J+1),W(J+1);
        vector<Z> u(J+1),v(J+1),w(J+1);
        double h=1./n,dt=h/sub,I=0;
        for(int j=0;j<=J;j++){
            double f;cin>>f>>N[j]>>W[j];
            u[j]=f;
            I+=(j?2:1)*h*f*f/N[j];
        }
        auto kick=[&](int j){
            int left=j?j-1:1;
            return N[j]*((W[j]*(u[j+1]-u[j])+W[j?j-1:0]*(u[left]-u[j]))*double(n*n)
                   -N[j]*(C+2*a-a*log(max(1e-200,norm(u[j]))))*u[j]);
        };
        for(int j=0;j<J;++j)v[j]=u[j]*Z(1.,-dt*Q/I)+.5*dt*dt*kick(j);
        double maxCharge=0.,amp=0.,phase=0.,prev=arg(u[0]),init=abs(u[0]);
        int end=64*n*sub;
        for(int s=0;s<end;s++){
            double q=0.;
            for(int j=0;j<J;j++){
                w[j]=2.*u[j]-v[j]+dt*dt*kick(j);
                if(s%(n*sub)==0)q+=(j?2:1)*h*imag(conj(u[j])*w[j])/(N[j]*dt);
            }
            if(s%(n*sub)==0)maxCharge=max(maxCharge,abs(q/Q-1));
            amp=max(amp,abs(abs(w[0])/init-1));
            double next=arg(w[0]);
            phase+=remainder(next-prev,2*acos(-1.));prev=next;
            u.swap(v);u.swap(w);
        }
        cout<<phase/64<<' '<<amp<<' '<<maxCharge<<'\n';
    }
}
"""
def launch(S,sub):
    row,F,W,N=S
    data=[row['n'],len(F)-1,row['C'],row['charge'],alpha,sub]
    return ' '.join(str(y) for y in data+[v for x in zip(F,N,W) for v in x])+'\n'
def run():
    rows=[];cases=[];stream=[]
    for r in (0,1,3):
        for n,box in [(4,24),(8,24),(16,24),(32,24),(64,24),(32,32)]:
            flat=solve(n,r,-1,box)
            for L in (-1,0,6,12,24,48,96,192):
                trial=solve(n,r,L,box)
                row=trial[0]
                row['ratio']=row['frequency']/flat[0]['frequency']
                rows.append(row)
                if L in (-1,0,6,24,96) and n in (8,16,32) and box==24:
                    for sub in ([4,8] if n==32 else [4]):
                        stream.append(launch(trial,sub))
                        cases.append(dict(r=r,n=n,L=L,sub=sub,ratio=row['ratio'],frequency=row['frequency']))
    with tempfile.TemporaryDirectory() as d:
        exe=Path(d)/'wave'
        subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17','-x','c++','-','-o',exe],input=src,check=True,text=True)
        out=subprocess.check_output([exe],input=''.join(stream),text=True).splitlines()
    refs={}
    assert len(out)==len(cases)
    for rec,line in zip(cases,out):
        freq,amp,dq=map(float,line.split())
        key=(rec['r'],rec['n'],rec['sub'])
        if rec['L']==-1:refs[key]=freq
        rec.update(measured=freq,measured_ratio=freq/refs[key],amplitude_change=amp,charge_drift=dq)
    def compare(n,box):
        return {(r['r'],r['L']):r['ratio'] for r in rows if r['n']==n and r['box']==box}
    for n,box in ((16,24),(64,24),(32,32)):
        ref=compare(32,24)
        print('spatial',n,box,max(abs(val-ref[k]) for k,val in compare(n,box).items()))
    for n,sub in ((8,4),(16,4),(32,4),(32,8)):
        q=[r for r in cases if r['n']==n and r['sub']==sub]
        print('dynamic',n,sub,max(abs(r['measured_ratio']-r['ratio']) for r in q),max(r['amplitude_change'] for r in q),max(r['charge_drift'] for r in q))
    print('shift',[(row['ratio']-.8)/row['predicted_leading_shift'] for row in rows if row['L']==192 and row['n']==64])
    print('residual',max(row['residual'] for row in rows))
    print('phase',[(r['r'],r['L'],r['measured_ratio']) for r in cases if r['sub']==8])
    assert all(row["residual"]<2e-10 for row in rows)
    assert all(abs(row["ratio"]-.8)<1e-10 for row in rows if row["L"]==0)
    assert all(abs((row["ratio"]-.8)/row["predicted_leading_shift"]-1)<.004 for row in rows if row["L"]==192 and row["n"]==64)
    assert all(abs(x["measured_ratio"]-x["ratio"])<.003/x["n"]**2*(4/x["sub"])**2 and x["charge_drift"]<1e-10 for x in cases)
    Path(__file__).with_name('results.json').write_text(json.dumps(dict(stationary=rows,evolution=cases),indent=2)+'\n')
if __name__=='__main__':run()
