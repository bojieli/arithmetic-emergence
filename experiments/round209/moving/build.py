from pathlib import Path
for stem in ('free','sphere'):
    s=Path('matched'+stem+'.cpp').read_text()
    a=s.index(' vector<Z> radial');b=s.index('};',s.index('return r>M*M?',a))+2
    s=s[:a]+''' vector<double> table((M*M+1)*n);
 for(auto &v:table)cin>>v;
 auto launch=[&](int i,int j,int a,double theta){
   int x=i-M,y=j-M,r=x*x+y*y;
   return r>M*M?Z{}:table[a*(M*M+1)+r]*polar(1.,34.35*theta/(4*h));
 };'''+s[b:]
    s=s.replace('time-30','time-34.35')
    Path(stem+'.cpp').write_text(s)
s=Path('template.cu').read_text()
a=s.index(',spectrum(M*M+1)');b=s.index(' if(!cin)',a)
s=s[:a]+''';
 vector<double>spectrum(n*(M*M+1));
 for(auto& val:spectrum)cin>>val;
'''+s[b:]
a=s.index('      int rad=');b=s.index('      for(int y=0;y<5;y++)displacement',a)
s=s[:a]+'''      int rad=(i-M)*(i-M)+(j-M)*(j-M);
      T phi=rad>M*M?T{}:spectrum[w*(M*M+1)+rad]*polar(1.,34.35*acos(.5*(p+d))/(4*h));
'''+s[b:]
s=s.replace('time-30','time-34.35')
Path('clock.cu').write_text(s)
s=Path('template.py').read_text().replace('/tmp/radial147.','/tmp/moving209.')
s=s[:s.index('        simulate({k:c')]+'''        for k,c in jobs(j).items():
            if (mode=='z' and not c['gamma']) or (mode=='a' and c['gamma']) or mode=='b':simulate({k:c})
'''
Path('submit.py').write_text(s)
s=Path('analysis.py').read_text().replace('t-30','t-34.35')
Path('observer.py').write_text(s[:s.index('def pathinfo')]+s[s.index('def compare'):s.index('def metrics')])
