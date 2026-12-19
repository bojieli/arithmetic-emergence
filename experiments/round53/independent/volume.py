from pathlib import Path
s=Path('kick.cu').read_text()
s=s[:s.index('    Z C{},D{};')]+r'''
    double linear=0,core=0,Ec=0,edge=0;
    for(int j=0;j<N;j++){
     double w=coord(j);
     linear+=w*E[j];
     if(abs(w)>L/2-10)edge+=E[j];
     double delta=remainder(w-center,L);
     if(abs(delta)<12){core+=delta*E[j];Ec+=E[j];}
    }
    printf("%d %d %d %.9g %.2f %.15g %.15g %.15g %.15g %.15g %.15g\n",m,S,L,v,t*dt,center,linear/e,center+core/Ec,1-Ec/e,edge/e,e);
'''+s[s.index('   }\n   swap(x,z);'):]
Path('volume.cu').write_text(s)
with open('volume.in','w') as f:
 for L in [120,640]:
  for m in [5,25]:
   for v in [20.34,20.46,20.54,20.64]:print(m,8,40,L,240,v,.01,file=f)
 print(5,16,80,640,240,20.64,.01,file=f)
