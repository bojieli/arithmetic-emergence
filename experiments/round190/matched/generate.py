from pathlib import Path
base=Path('../../round180/dressed')
s=(base/'model.cu').read_text()
s=s.replace('const double2*prev,double*part){','const double2*prev,double*part,const double*B,int mode,double gamma){')
a=s.index('  for(int hop=1;hop<=5;hop+=4)')
b=s.index(' }\n accumulate(values,part);',a)
s=s[:a]+'''  double phi=6.612578568528557e-05;
  double b0=mode==4?phi/sqrt(1+phi*phi):0.;
  bool local=mode==1||mode==2;
  double bi=local?B[i]:b0;
  for(int hop=1;hop<=5;hop++){
   if(hop==2||hop==3)continue;
   int j=i+M*n*(wrap(w+hop)-w);
   double bj=local?B[j]:b0;
   double2 u=f[j];
   double bare=hop==1?K:hop==4?0.:W5;
   double blend=hop==1?.8*K:hop==4?.2*K:0.;
   values[1]+=weight*.2*hop*(bare-gamma*blend*(bi+bj))*(a.x*u.y-a.y*u.x);
  }
''' + s[b:]
s=s.replace('speedmoments<<<NB,BS>>>(f,v,partial);','speedmoments<<<NB,BS>>>(f,v,partial,S,mode,gamma);')
s=s.replace('  d[9]=ar*ar+ai*ai;', '''  d[9]=ar*ar+ai*ai;
  for(int hop=2;hop<=4;hop+=2){
   double r1,i1,r2,i2,tmp;
   odd(q,sq,b,cache,k+M*n*(wrap(w+hop)-w),final,mode,r1,i1,tmp);
   odd(q,sq,b,cache,k+M*n*(wrap(w-hop)-w),final,mode,r2,i2,tmp);
   d[9+hop/2]=(pr*(r1-r2)+pii*(i1-i2))/(.4*hop*.2);
  }''')
s=s.replace('int prev_r=-1;double prev_speed=-5,prev_root=0.;','double root=0.,free_root=0.,slope=0.;')
a=s.index('    double y=response(momentum0);')
b=s.index('  OK(cudaMemset(output,0,host.size()',a)
s=s[:a]+'''    root=mode==0?momentum0:free_root;
    double y=response(root);
    for(int it=0;it<12&&fabs(y-speed)>1.e-12;it++){
     double sec=slope;
     if(mode==0){
      double h=.00005;
      double p1=response(root-h),p2=response(root+h);
      sec=(p2-p1)/(2*h);
     }
     if(!isfinite(sec)||sec<.02)return 15;
     root+=(speed-y)/sec;
     y=response(root);
    }
    if(mode==0){
     free_root=root;
     double h=.00005;
     double p1=response(root-h),p2=response(root+h);
     slope=(p2-p1)/(2*h);
     y=response(root);
    }
    if(!isfinite(y)||fabs(y-speed)>1.e-10||slope<.02)return 12;
    fprintf(stderr,"prepV %d %d %.17g %.17g %.17g %.17g\\n",mode,r,speed,root,y,slope);
   }
   momentum0=root;
  }
''' +s[b:]
Path('model.cu').write_text(s)
s=(base/'score.py').read_text().replace('norm=x[9])','norm=x[9],P2=x[10],P4=x[11],J=x[2])')
Path('score.py').write_text(s)
