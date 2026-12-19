from pathlib import Path
s=Path('../../round164/even/six.cpp').read_text()
s=s.replace('tau/6','tau/7').replace('gap=3-sqrt(3.)','gap=1.2751294694326845').replace('(x%6+6)%6','(x%7+7)%7')
s=s.replace('int d,q=1','int mask,reuse,d,q=1').replace('%lf%lf%lf",&d,&a,&b,&gamma,&alpha,&beta)==6','%lf%lf%lf%d%d",&d,&a,&b,&gamma,&alpha,&beta,&mask,&reuse)==8')
s=s.replace('L*6*d','L*7*d').replace('36','49').replace('e/6,k','e/7,k').replace('m/6','m/7').replace('m%6','m%7')
s=s.replace('psi[m]=(q&&y%3?(sqrt(3.)-1)/2:1.)*root(q?-2*q*x*y:y);','''const double v[]={1.,.3624352652825158,.14888804105721784,.3115523497122332};
   psi[m]=v[min(y,7-y)]*root(-2*x*y);''')
s=s.replace('   auto [A,da]=profile(x+30,2.5); auto [D,dd]=profile(x-30,2.5);','')
s=s[:s.index('   if(a>=0)')]+'''   for(int r=0;r<2;r++){
    int Aidx=r?rem(-a):a,l=r&&!reuse?2:0,k=r&&!reuse?6:1;
    double dist=30+246*h*r;
    auto [A,da]=profile(x+dist,2.5); auto [D,dd]=profile(x-dist,2.5);
    if(mask&(1<<(2*r))){
     int i=49*w+7*Aidx;Z v=amp*root(l*(w-W/2))*polar(1.,alpha);
     u[i].f+=v*A;past[i].f-=v*speed*da/H;
    }
    if(mask&(2<<(2*r)))for(int x=0;x<7;x++){
     int i=49*w+7*x+b;Z v=amp*root(k*(w-W/2))*polar(1.,beta);
     u[i].f+=v*D;past[i].f+=v*speed*dd/H;
    }
   }
'''+s[s.index('  }\n  for(auto p:'):]
s=s.replace('a=-2-pass%2;a<=3-pass%2','a=-3;a<=3').replace('tmp[i]=z/6.','tmp[i]=z/7.')
s=s.replace('49+6*rem','49+7*rem').replace('idx(w,6)','idx(w,7)').replace('idx(w,-6)','idx(w,-7)').replace('192*d','280*d')
s=s[:s.index('   if(n>=28')]+Path('read.inc').read_text()+s[s.index('   if(n==280*d)'):]
s=s.replace('t[6],t2[6]','t[7],t2[7]').replace('x<6','x<7').replace('49+6*','49+7*').replace('%6,t','%7,t').replace('((x+1)%6)','((x+1)%7)').replace('1,k,5*k/6','1,k,6*k/7').replace('idx(w,5)+m,1,1,0,k/6','idx(w,6)+m,1,1,0,k/7')
Path('seven.cpp').write_text(s)
