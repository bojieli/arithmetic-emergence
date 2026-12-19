from pathlib import Path
s=Path('../../round141/modal/modes.cpp').read_text()
s=s[:s.index('   if(n%(d/2)')]+'''   if(n>=28*6*d && n%(3*d)==0){
    auto sample=[&](int N){
     R hker(1,1);
     for(int l=0;l<N;l++){
      R next(hker.size()+5);
      for(int j=0;j<int(hker.size());j++)for(int q=0;q<6;q++)next[j+q]+=hker[j]/6;
      hker.swap(next);
     }
     Z I{},V{},A{},D{};double E=0;
     for(int j=0;j<int(hker.size());j++){
      int l=j-int(hker.size())/2,w=W/2+l;
      Z c{},f{};double m=0;
      for(int x=0;x<36;x++){
       int i=w*36+x;
       c+=u[i].r*conj(psi[x])/zeta;
       f+=u[i].f/36.;m+=u[i].m/36.;
      }
      E+=hker[j]*norm(c); I+=hker[j]*norm(c)*root(-l);
      A+=hker[j]*f;D+=hker[j]*f*root(-l);V+=hker[j]*m*root(-l);
     }
     printf(" %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g",E,real(I)/E,imag(I)/E,real(V),imag(V),real(A),imag(A),real(D),imag(D));
    };
    printf("%.17g %.17g",n*h,peak);sample(2*d);puts("");
   }
   if(n==192*d)break;
'''+s[s.index('   R neutral(V)'):]
s=s.replace('tau/5','tau/6').replace('(5-sqrt(5.))/2','3-sqrt(3.)').replace('(x%5+5)%5','(x%6+6)%6')
s=s[:s.index(' int d,q')]+''' int d,q=1,a,b,spin=1,L=120,outmode=1;
 double gamma,clock=.15,amp=3,alpha,beta;
 while(scanf("%d%d%d%lf%lf%lf",&d,&a,&b,&gamma,&alpha,&beta)==6){
  int W=L*6*d,V=36*W;
  double e=1./d,h=e/6,k=K*e*e,j=1+K-k,wave=.10*spin;
'''+s[s.index('  vector<Wave>'):]
s=s.replace('25','36').replace('m/5','m/6').replace('m%5','m%6')
s=s.replace('q&&y?(sqrt(5.)-1)/4','q&&y%3?(sqrt(3.)-1)/2')
s=s.replace('abs(Y)<18','abs(Y)<19.5').replace('tau*Y/72','tau*Y/78').replace('tau/72*sin(tau*Y/36)','tau/78*sin(tau*Y/39)')
s=s.replace('36+5*a','36+6*a').replace('.f=amp*A;', '.f=amp*A*polar(1.,alpha);').replace('speed*da/H;', 'speed*da/H*polar(1.,alpha);')
s=s.replace('x<5','x<6').replace('+5*x','+6*x').replace('root(w-W/2+phase)','root(w-W/2)*polar(1.,beta)')
s=s.replace('pass<24','pass<3*d').replace('a=-2;a<=2','a=-2-pass%2;a<=3-pass%2').replace('tmp[i]=.2*z','tmp[i]=z/6.')
s=s.replace('36+5*rem','36+6*rem').replace('idx(w,5)','idx(w,6)').replace('idx(w,-5)','idx(w,-6)').replace('n<=360*d','n<=192*d')
s=s.replace('t[5],t2[5]','t[6],t2[6]').replace('36+5*((x+1)%5)','36+6*((x+1)%6)').replace('(y+1)%5','(y+1)%6')
s=s.replace('1,k,.8*k','1,k,5*k/6').replace('idx(w,4)+m,1,1,0,.2*k','idx(w,5)+m,1,1,0,k/6')
s=s.replace('step=n?.04:.02','step=(n?1.:.5)/36')
Path('six.cpp').write_text(s)
