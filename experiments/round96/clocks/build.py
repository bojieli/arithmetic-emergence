from pathlib import Path
p=Path('original.cu').read_text()
a=p[:p.index('__global__ void observe')]
a=a.replace('cell[5];','cell[5],target,q2,v2,a2,b2,cell2[5];').replace('f[10]','f[32]').replace('k<10;k++','k<32;k++')
a=a.replace('p[5*j+k]=bp[index]+P*(f*c.a-s*c.b);','''p[5*j+k]=bp[index]+P*(f*c.a-s*c.b);
  double v=c.q2*W+4*pi*k/5,k0=c.eps*c.cell2[x%5],z1=z+dt*c.v2;
  u[5*j+k]+=k0*exp(-(X*X+Y*Y+z*z)/(2*c.width*c.width))*cos(v);
  p[5*j+k]+=k0*exp(-(X*X+Y*Y+z1*z1)/(2*c.width*c.width))*(cos(v)*c.a2-sin(v)*c.b2);''')
b=p[p.index('int main(){'):]
b=b.replace('for(double &x:c.cell)cin>>x;', '''for(double &x:c.cell)cin>>x;
  cin>>c.target>>c.q2>>c.v2>>c.a2>>c.b2;
  for(double &x:c.cell2)cin>>x;''')
b=b.replace('nb=(n*n+255)/256','nb=(N/5+255)/256').replace('sizeof(Row)*nb*n','sizeof(Row)*nb')
b=b[:b.index('    harmonic<<<')]+'''    observe<<<nb,256>>>(c,u,p,t,part);
    collapse<<<1,256>>>(part,out,nb);
    Row total;OK(cudaMemcpy(&total,out,sizeof(Row),cudaMemcpyDeviceToHost));
    cout<<id<<" "<<t;
    for(double v:total.f)cout<<" "<<v;
'''+b[b.index('    cout<<"\\n";'):]
Path('force.cu').write_text(a+Path('joint.inc').read_text()+b)
