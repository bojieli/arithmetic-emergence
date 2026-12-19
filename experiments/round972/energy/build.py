from pathlib import Path
s=Path('../../round946/impulse/impulse.cpp').read_text()
s=s[:s.index('  if(n%lround')]+'''  if(n%lround(1./dt)==0&&n*dt>=445){
   moments(F,P,wt);
  }
'''+s[s.index('  for(int i=0;i<L;i++)inc'):]
s=s.replace(' Row F,P,Y;', ' Row F,P;').replace(' V u(N*L),',' if(fread(wt,4,N,stdin)!=N)return 3;\n V u(N*L),')
s=s.replace('w[j]=(1+x)*Y.f[j]+r*r*p*p/6.;','').replace('graph(w,e);','').replace('w[j]=.5*Y.f[j]*m[j]+x*e[j]+r*r*p*b[j]/3.;','').replace('Y.step(w,n);','')
s=s.replace('int main(int argc,char**argv){',Path('moments.cpp').read_text()+'\nint main(int argc,char**argv){')
Path('body.cpp').write_text(s)
