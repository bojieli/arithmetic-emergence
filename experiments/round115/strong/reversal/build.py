from pathlib import Path
s=Path('bond.cu').read_text()
s=s.replace('row.f[4]=fabs(U-bg);row.f[5]=pk;row.f[6]=S;row.f[7]=-S;','''row.f[4]=acc(U,0.);row.f[5]=0.;
  for(int k=0;k<5;k++)row.f[5]+=.2*acc(u[i+k],0.);
  row.f[6]=pk;row.f[7]=fabs(U-bg);''')
s=s.replace('k<4?reduce(', 'k<6?reduce(').replace('k<4?v+parts','k<6?v+parts')
s=s[:s.index('  for(int t=0;t<=c.steps;t++)')]+'''  vector<double> checker(c.steps+3);
  OK(cudaMemcpy(checker.data(),B,(c.steps+3)*sizeof(double),cudaMemcpyDeviceToHost));
'''+s[s.index('  for(int t=0;t<=c.steps;t++)'):]
s=s[:s.index('   if(t<=128')]+'''   {
'''+s[s.index('    neutral<<<'):s.index('    OK(cudaMemcpy(z.data()')]+'''    Row zrow={};
    for(int w=0;w<c.n;w++)
     for(int k=0;k<8;k++)zrow.f[k]=k<6?zrow.f[k]+y[w].f[k]:max(zrow.f[k],y[w].f[k]);
    cout<<id<<" "<<t<<" "<<checker[t+1];
    for(int k=0;k<8;k++)cout<<" "<<zrow.f[k]/(k<6?(N/5):1);
    cout<<endl;
    if(zrow.f[6]>1.e6||!isfinite(zrow.f[0]))break;
   }
'''+s[s.index('   if(t==c.steps)break;'):]
Path('reversal.cu').write_text(s)
s=Path('template.py').read_text().split('def jobs(')[0].replace('bond.cu','reversal.cu').replace('bond115','reversal115').replace('x[-3]','x[-2]')
Path('gpu.py').write_text(s+'''if __name__=='__main__':
    subprocess.run(['shasum','-a','256','-c','protocol.sha256'],check=True)
    for name in sys.argv[1:]:
        _,width,sign=name.split('_')
        c=config(0,.001*int(sign),2,1600)
        c.update(radius=1,width=int(width)/10)
        launch({name:c})
''')
