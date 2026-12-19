from pathlib import Path
s=Path('../../round594/static/test.cpp').read_text()
s=s.replace('force(false,mode!="native")','force(false,false)')
s=s.replace('if(mode=="mapped")','if(H!=0)').replace('  double mean[125]={};','  double mean[125]={};')
s=s.replace('   u[id(x,y,z)][i]+=mean[id(2*x,2*y,0)]-mean[id(x,y,0)];','''   {int c=id(x,y,z);u[c][i]+=H*(u[c][i]-mean[id(x,y,0)]);p[c][i]*=1-H;}''')
s=s.replace('s%int(round(1./dt))','s%int(round(2./dt))')
s=s.replace('bool tangent=H==0;','bool tangent=false;')
s=s.replace('      fwrite(out,sizeof(out),1,stdout);','''      static double re0[25],im0[25];double amp=0,x=0,y=0,l=0,m=0;
      for(int a=0;a<25;a++){
       double re=0,im=0;
       for(int z=0;z<5;z++){
        re+=out[0][5*a+z]*cos(4*M_PI*z/5)/5;
        im+=out[0][5*a+z]*sin(4*M_PI*z/5)/5;}
       if(s==0){re0[a]=re;im0[a]=im;}
       amp+=re*re+im*im;x+=re*re0[a]+im*im0[a];y+=im*re0[a]-re*im0[a];
       l+=re*re0[a]-im*im0[a];m+=im*re0[a]+re*im0[a];}
      double res[]={sqrt(amp),x,y,l,m};
      fwrite(res,sizeof(res),1,stdout);''')
Path('native.cpp').write_text(s)
