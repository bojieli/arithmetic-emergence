from pathlib import Path
t=Path('../../round1322/balance/balance.cpp').read_text()
t=t.replace('sprintf(name,','snprintf(name,sizeof(name),')
t=t.replace('double r=i,y=r/s;', 'double r=i;').replace('if(y>1024)', 'double y=r/s*exp((j==0?0:j==1?-1:1)*factor); if(y>1024)')
t=t.replace('A0=interp(1)/(s*s),A1=interp(2)/(s*s)','A0=interp(1)*exp(-1.5*factor)/(s*s),A1=interp(2)*exp(1.5*factor)/(s*s)').replace('w=r*factor*','w=r*')
t=t.replace('for(int i=1;i<=n;i++){','double norms[2]={},first[2]={};\n for(int i=1;i<=n;i++){',1)
t=t.replace('*u+=w*','''if(j==0){
      norms[l]+=w*w;
      if(i==1)first[l]=w;
      if(i==2)fprintf(stderr,"curvature %d %.16g\\n",l,.95*(w/first[l]-2));
    }
    *u+=w*''')
t=t.replace(' auto drift=', ' fprintf(stderr,"norms %.16g %.16g\\n",norms[0],norms[1]);\n auto drift=')
Path('relative.cpp').write_text(t)
