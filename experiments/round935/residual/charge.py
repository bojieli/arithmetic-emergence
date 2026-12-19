from pathlib import Path
s=Path('scatter.cpp').read_text()
chunk=Path('../../round906/scatter/charged.cpp').read_text().split('void translate')[1].split('void evolve')[0]
s=s.replace('void plain(', 'void project'+chunk+'''void receiver(Row&F,Row&Y,V&B,int n){
 static V u(N*L),m(N*L),v(N*L),w(N*L),q(N*L),p(N*L);
 for(int j=0;j<N*L;j++){
  double x=F.f[j],y=x+Y.f[j]+B[j];u[j]=x*(2+x);v[j]=y*(2+y);q[j]=B[j]*(2+B[j]);
 }
 graph(u,m);graph(v,w);graph(q,p);
 for(int j=0;j<N*L;j++){
  double x=1+F.f[j];
  u[j]=.5*m[j]*x;v[j]=.5*w[j]*(x+Y.f[j]+B[j])-u[j]-.5*p[j]*(1+B[j]);
 }
 F.step(u,n);Y.step(v,n);
}
void plain(''')
s=s.replace('back(L);','back(N*L);').replace('translate(S,C);','project(S,back,true);').replace('for(int i=0;i<L;i++)back[i]=C[i]+U[i]+V1[i];','for(int k=0;k<N;k++)for(int i=0;i<L;i++)back[k*L+i]+=U[i]+V1[i];').replace('for(auto p:{&C,&U,&V1})fwrite(p->data(),8,1,stdout);','for(int k=0;k<N;k++)fwrite(back.data()+k*L,8,1,stdout);').replace('plain(R,Z,back,n);','receiver(R,Z,back,n);')
Path('charge.cpp').write_text(s)
s=Path('run.py').read_text().replace("'./scatter'","'./charge'").replace('R,Z=z[:,:-3].reshape(T+1,2,65)','R,Z,B=z.reshape(T+1,3,65)').replace(' C,U,V=z[:,-3:].T','').replace('R+Z+(C+U+V)[:,None]','R+Z+B').replace('ref,obs,C,U,V','ref,obs,B.mean(1)').replace("f'scalar","f'charge")
Path('charged.py').write_text(s)
