from pathlib import Path
src=Path('../../round110/branch')
s=(src/'model.cu').read_text()
s=s.replace('n=SIDE,V=n*n*n','n=SIDE,H=n/2,M=H+1,V=M*n*M').replace('R=206','R=406')
s=s.replace('int x=k%n,y=k/n%n,w=k/n/n;','int x=k%M,y=k/M%n,w=k/M/n;')
s=s.replace('__device__ int spatial(int x,int y,int w){return (x+n*10)%n+n*((y+n*10)%n+n*((w+n*10)%n));}', '''__device__ int fold(int i){return i<0?-i:i>H?n-i:i;}
__device__ int mirrorY(int y){return y==0?0:n-y;}
__device__ int spatial(int x,int y,int w){
 x=wrap(x);w=wrap(w);
 if(x>H){x=fold(x);y=-y;}
 return x+M*(wrap(y)+n*fold(w));
}
__device__ int alongX(int x,int y,int w){
 if(x<0||x>H){x=fold(x);y=mirrorY(y);}
 return x+M*(y+n*w);
}''')
start=s.index(' int k=x+n*(y+n*w);')
end=s.index(' return C*.5*a[i]-K*s-t;',start)
s=s[:start]+''' int k=x+M*(y+n*w);
 unsigned base=unsigned(z)*V,i=base+k;
 int b=multi?x%5:0;
 double s=a[base+alongX(x+1,y,w)]+a[k+M*(wrap(y+1)-y)+unsigned((z+b)%5)*V]+a[i+M*n*(fold(w+1)-w)]
   +a[base+alongX(x-1,y,w)]+a[k+M*(wrap(y-1)-y)+unsigned((z+5-b)%5)*V]+a[i+M*n*(fold(w-1)-w)];
 double t=a[base+alongX(x+5,y,w)]+a[i+M*(wrap(y+5)-y)]+a[i+M*n*(fold(w+5)-w)]
   +a[base+alongX(x-5,y,w)]+a[i+M*(wrap(y-5)-y)]+a[i+M*n*(fold(w-5)-w)];
'''+s[end:]
s=s.replace('  d[10]=5*g;', '''  d[10]=5*g;
  int weight=(x==0||x==H?1:2)*(w==0||w==H?1:2);
  for(int c=0;c<NC;c++)d[c]*=weight;''')
Path('model.cu').write_text(s)
s=(src/'launch.sh').read_text().replace('lowpilot|highpilot|lower|equalE|equalL|equalE800','check700|pilot|matched1300|matched1360|fixed1300')
Path('launch.sh').write_text(s)
s=(src/'cases.py').read_text()
s=s[:s.index('amps=')]+'''amp=json.loads(Path('matching.json').read_text())['amplitude'] if Path('matching.json').exists() else None
cases={'check700':(700,10.,320,1,.075,1),'pilot':(820,24.,8,1,.075,1),
 'matched1300':(1300,24.,600,1,amp,1),'matched1360':(1360,24.,600,1,amp,1),'fixed1300':(1300,24.,600,1,.075,1)}
'''+s[s.index('def design'):]
s=s.replace('print(r,T,taper,120,','print(r,T,taper,120 if s==10 else 280,')
Path('cases.py').write_text(s)
