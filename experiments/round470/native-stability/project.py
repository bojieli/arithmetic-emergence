import numpy as np
x=np.arange(5);U=np.roll(np.eye(5),1,axis=1)
A=[]
for k in range(5):
 M=(np.diag(4-2*np.cos(2*np.pi*(1+k*x)/5))-U-U.T)/8
 v=np.linalg.eigh(M)[1][:,0]
 A.append(v*np.sign(sum(v)))
with open('modes.h','w') as f:
 f.write('double modes[5][5]={'+','.join('{'+','.join(map(str,v))+'}' for v in A)+'};')
s=open('test.cpp').read().replace('using namespace std;', 'using namespace std;\n#include "modes.h"')
s=s.replace('t core whole ucore','t core whole ucore E50 E100 E200 z0 z1 z2 z3 z4 lo0 lo1 lo2 lo3 lo4 Re0 Im0 Re1 Im1 Re2 Im2 Re3 Im3 Re4 Im4')
s=s.replace('<<sqrt(base*h/M)<<endl;',r'''<<sqrt(base*h/M);
 assert(!rev&&!wy);
 double energy=0,amp[5]={},low[5]={};complex<double> phase[5]={},U[5],V[5];
 complex<double> roots[5];for(int j=0;j<5;j++)roots[j]=polar(1.,-2*M_PI*j/5);
 for(int k=1;k<=round(200/h);k++){
 double en=0;
 for(int c=0;c<M;c++){
 auto u=x[c];
 double d=((k==1?-u[k]:u[k-2])-u[k+2]+8*(u[k+1]-u[k-1]))/(12*h)-u[k]*ir[k];
 en+=.5*(d*d+v[c][k]*v[c][k])-.25*(u[k]+r[k])*g[c][k];
 }
 en*=4*M_PI*h/M;
 if(k==round(50/h)||k==round(100/h)||k==round(200/h))cout<<" "<<energy+en/3;
 energy+=en*((k%2)?4.:2.)/3;
 if(k>round(100/h))continue;
 complex<double> q[5]={},vel[5]={};
 for(int i=0;i<5;i++){
 for(int z=0;z<5;z++){
 U[z]=0;V[z]=0;
 for(int j=0;j<5;j++){int c=id(i,j,z);U[z]+=roots[j]*x[c][k];V[z]+=roots[j]*v[c][k];}
 }
 for(int l=0;l<5;l++){
 complex<double> a1=0,a2=0;for(int z=0;z<5;z++){a1+=U[z]*roots[l*z%5];a2+=V[z]*roots[l*z%5];}
 amp[l]+=norm(a1)+norm(a2)/.16;
 q[l]+=modes[l][i]*a1;vel[l]+=modes[l][i]*a2;
 }}
 for(int l=0;l<5;l++){
 low[l]+=norm(q[l])+norm(vel[l])/.16;
 phase[l]+=q[l]*(r[k]*exp(-r[k]/10));
 }}
 for(double d:amp)cout<<" "<<d;
 for(double d:low)cout<<" "<<d;
 for(auto d:phase)cout<<" "<<d.real()<<" "<<d.imag();
 cout<<endl;''')
open('project.cpp','w').write(s)
