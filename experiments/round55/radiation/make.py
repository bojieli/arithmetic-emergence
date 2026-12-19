from pathlib import Path
x=Path('kick.cu').read_text()
y=x.replace('    Z C{},D{};', '''    double totalcenter=center,localE=0,localmoment=0,farE=0,farmoment=0;
    for(int j=0;j<N;j++){
     double r=remainder(coord(j)-totalcenter,L);
     if(abs(r)<=12){localE+=E[j];localmoment+=E[j]*r;}
     else{farE+=E[j];farmoment+=E[j]*r;}
    }
    center=remainder(totalcenter+localmoment/localE,L);
    ce=cw=0;
    for(int j=0;j<N;j++)if(abs(remainder(coord(j)-center,L))<=5){ce+=E[j];cw+=W[j];}
    Z C{},D{};''').replace('%.15g\\n",m,S,d,L,T,v,eps','%.15g %.15g %.15g %.15g %.15g\\n",m,S,d,L,T,v,eps').replace('abs(wp)/w);','abs(wp)/w,totalcenter,localE,farE,farmoment/fmax(farE,1e-100));')
Path('core.cu').write_text(y)
for name,T in [('early',40),('late',240)]:
 with open(name+'.in','w') as f:
  for s in [8,16]:
   for m in [5,25]:
    for k in [20,20.28,20.42,20.52,20.57,20.61,20.67,20.72,20.78,20.85,20.92]:
     print(m,s,5*s,160,T,k,.01,file=f)
