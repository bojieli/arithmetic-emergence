from pathlib import Path
s=Path('../slab/slab.cu').read_text().replace('if(fabs(d)>4)','if(fabs(d)>RADIUS)').replace('int N=atoi(argv[1])','int N=atoi(argv[1])').replace(',solo=0','')
s=s.replace('if(t==0||t==2)inject<<<(K+255)/256,256>>>(N,d1,t,center[0]);','if(t==0||t==2){inject<<<(K+255)/256,256>>>(N,d1,t,center[0]);if(atoi(argv[2]))inject<<<(K+255)/256,256>>>(N,d2,t,center[0]);}')
s=s.replace('t<=602','t<=603').replace('t<602','t<603')
s=s.replace('for(int mode=0;mode<3;mode++){','for(int mode=0;mode<2;mode++){vector<double2> prior(N*25),prior2(N*25);')
s=s.replace('if(t==3||t==182||t==242||t==302||t==482||t==542||t==602)','if(t>=181 && ((t-2)%5==0||(t-2)%5==1||(t-2)%5==4))')
i=s.index('    for(int k=0;k<25;k++){');j=s.index('    fflush(stdout);',i)
s=s[:i]+'''    if((t-2)%5==1)for(int k=0;k<25;k++){
     double re=0,im=0,all=0,m[3]={},dr=0,di=0,dall=0,dm[3]={};
     for(int i=0;i<N;i++){
      int ix=k*N+i;
      auto h=prior[ix];double r=h.x*h.x+h.y*h.y;all+=r;
      double dx=(out[ix].x-prior2[ix].x)/.4,dy=(out[ix].y-prior2[ix].y)/.4,rr=dx*dx+dy*dy;dall+=rr;
      for(int a=0;a<3;a++)if(abs(remainder(.2*i-((1-a)*center[t-1]+a*center[0]),.2*N))<=5){
       m[a]+=r;dm[a]+=rr;if(!a){re+=h.x;im+=h.y;dr+=dx;di+=dy;}
      }
     }
     printf("%d %d %d %d %d %d",RADIUS,atoi(argv[2]),mode,(t-3)/5,k/5,k%5);
     for(double x:{re,im,all,m[0],m[1],m[2],dr,di,dall,dm[0],dm[1],dm[2]})printf(" %.17g",x);
     puts("");
    }
    prior2.swap(prior);prior.swap(out);
'''+s[j:]
Path('capture.cu').write_text(s)
