from pathlib import Path
s=Path('template.cu').read_text()
s=s[:s.index(' if(w==-5')]+'}\n'+Path('write.inc').read_text()+s[s.index('__global__ void step'):]
p=s.index(' int i=blockIdx.x*256',s.index('__global__ void step'))
s=s[:p]+''' int R=5*tick;
 int j=blockIdx.x*256+threadIdx.x,sy=46+2*R,sx=10+2*R;
 if(j>=sx*sy*(3+2*R)*5)return;
 int w=j/(5*sy*sx)-R-1,y=j/5%sy-R-25,x=j/(5*sy)%sx-R-5,z=j%5;
 if(max(0,max(-5-x,x-4))+max(0,max(-25-y,y-20))+max(0,abs(w)-1)>R)return;
 int i=site(x,y,w,z);
 x+=X/2;y+=Y/2;w+=W/2;
'''+s[s.index(' double s=u[i],d=0;',p):]
s=s.replace('int main(){','int main(int argc,char**argv){')
s=s.replace('    for(int ia=-1;', '''    for(int trial=1;trial+1<argc;trial+=2){
    int mode=atoi(argv[trial]);double eps=atof(argv[trial+1]);
    for(int ia=-1;''')
a=s.index('      if(t==2')
b=s.index('      observe',a)
s=s[:a]+'''      if(t<=1&&ib>=0)inject<<<(D+255)/256,256>>>(q,ib,phase,1,t,mode,eps);
      if(t>=2&&t<=3&&ia>=0)inject<<<(D+255)/256,256>>>(q,ia,phase,0,t-2,mode,eps);
      int left=25-phase-t,R=5*left,sites=(10+2*R)*(46+2*R)*(3+2*R)*5;
      step<<<(sites+255)/256,256>>>(q,p,src,bad,center,left);swap(q,p);
'''+s[b:]
a=s.index('     fprintf(stderr,"run')
b=s.index('   rest<<<',a)
s=s[:a]+'''     if(flag){fprintf(stderr,"guard %d phase %d a %d b %d\\n",mode,phase,ia,ib);exit(9);}
     if(mode==0)fwrite(data.data(),8,data.size(),stdout);
     else for(int t=0;t<34;t++){
        double* row=data.data()+502*t;
        double reduced[32]={};
        for(int i=0;i<100;i++){
          double sum=0; int k=i/10%5;
          for(int z=0;z<5;z++){double a=row[5*i+z];sum+=a;reduced[5*k+z]+=a;}
          for(int z=0;z<5;z++)reduced[25+k]+=fabs(5*row[5*i+z]-sum);
        }
        reduced[30]=row[500];reduced[31]=row[501];fwrite(reduced,8,32,stdout);
     }
    }
    fflush(stdout);fprintf(stderr,"phase %d mode %d completed\\n",phase,mode);
    }
   }
'''+s[b:]
Path('test.cu').write_text(s)
