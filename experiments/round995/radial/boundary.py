from pathlib import Path
s=Path('control.py').read_text().replace("if name=='loaded':","if name=='compact':").replace('a=np.clip((1820-r)/120,0,1)','a=np.clip((96-r*c)/16,0,1)').replace("('./later' if name=='later' else './solve')","'./surface'").replace('np.savez_compressed(f\'','np.savez_compressed(f\'surf')
Path('surface.py').write_text(s)
s=Path('solve.cpp').read_text().replace('  for(int m=0;m<4;m++){','''  double mforce=data[i];
  for(int m=0;m<4;m++){''')
s=s[:s.index('   if(!m){')]+s[s.index('   if(d<=0)'):]
s=s.replace('    o[3]+=weight*p*(k-mu*mu*s-2*V0);','''    o[3]+=weight*p*(k-mu*mu*s-2*V0);
    double dp=60*u*(1-u)*(1-2*u)/(w*w);
    double A=weight*r*(1-mu*mu),rr=.5*(k+s)-V0;
    o[4]+=A*p*g*mforce;
    o[5]+=A*.5*r*dp*mforce*(v+mu*g);
    // Integrate over a thin radial shell straddling the cut
    for(int c=b;c<=b+1&&c<bins;c++){
     double center=floor(cuts[c]/(.712768189823743*h))+.5;
     double rho=abs(i-center),sh=rho==.5?9./16.:(rho==1.5?-1./16.:0.);
     if(sh){
      acc[m][c][6]+=sh*A*p*rr/h;
      acc[m][c][7]+=sh*A*.5*r*dp*(a+mu*rr)/h;
     }
    }
    if(b>0){
     int c=b-1;
     double center=floor(cuts[c]/(.712768189823743*h))+.5;
     double rho=abs(i-center),sh=rho==.5?9./16.:(rho==1.5?-1./16.:0.);
     if(sh){
      acc[m][c][6]+=sh*A*p*rr/h;
      acc[m][c][7]+=sh*A*.5*r*dp*(a+mu*rr)/h;
     }
    }''')
Path('surface.cpp').write_text(s)
s=Path('surface.py').read_text().replace('z=z[:,:,:,:4],en=z[:,0,:,4:]','q=simpson(np.concatenate([np.zeros_like(z[:1]),z]),dx=.4,axis=0)/E*1.e6')
Path('surface.py').write_text(s)
