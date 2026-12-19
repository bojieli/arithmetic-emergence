from pathlib import Path
s=Path('source.cu').read_text().split('int main(')[0]
s=s[:s.index('__global__ void vacuum')]+Path('background.inc').read_text()+s[s.index('__global__ void init'):]
s=s.replace('int m,n,steps,r;','int m,n,steps,r,ramp,hold,bg,bx,bw;double j;')
s=s.replace('double f[8];','double f[10];')
s=s.replace('init(Config c,double*u,double*p){','init(Config c,double*u,double*p,double*bu,double*bp,double*bs,double*src){')
s=s.replace('double B=(x+y+w)%2?-A:A;','int index=idx(x-c.bx,y,w-c.bw,m);double B=bu[index];src[j]=bs[index];')
s=s.replace('=B+P*(f*c.a-s*c.b);','=bp[index]+P*(f*c.a-s*c.b);')
s=s.replace('advance(q,p[i],acc(q,lap));','advance(q,p[i],acc(q,lap)+B[j]);')
s=s.replace('for(int k=0;k<8;k++){','for(int k=0;k<10;k++){')
s=s.replace('u[idx]-s*B[t+1]','u[idx]-u[idx-k]')
s=s[:s.index('   // For a neutral')]+'''   im-=a*diff*sin(angle);
  }
 }
 double f=.4/norm;
 out[w]=make_double2(f*re,f*im);
}
'''+s[s.index('__global__ void harmonic'):]
s=s.replace('const double*p,Row*parts){','const double*p,Row*parts,const double*src){')
s=s.replace('acc(q,lap[k])','acc(q,lap[k])+src[w*m*m+j]')
s=s.replace('energy+=V(q)-V(avg);','''double d=q-avg;
   energy+=.5*d*d*(1.1-.2*log(fabs(avg)))-.1*(q*q*log1p(d/avg)-d*avg);''')
s=s.replace('double data[4]={energy,current,inner?energy:0.,inner?current:0.};\n for(int k=0;k<4;k++){','''double tx=2*pi*(j%m)/m,ty=2*pi*(j/m)/m;
 double data[10]={energy,current,energy*cos(tx),energy*sin(tx),energy*cos(ty),energy*sin(ty),current*cos(tx),current*sin(tx),current*cos(ty),current*sin(ty)};
 for(int k=0;k<10;k++){''')
s+=Path('main.inc').read_text()
Path('force.cu').write_text(s)
