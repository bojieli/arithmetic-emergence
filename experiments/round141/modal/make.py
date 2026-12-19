from pathlib import Path
s=Path('../../round140/modal/modes.cpp').read_text()
s=s.replace('  auto idx=', '''  for(auto p:{&u,&past}){
   U tmp(V);
   for(int pass=0;pass<24;pass++){
    for(int i=0;i<V;i++){
     Z z{};
     for(int a=-2;a<=2;a++)z+=(*p)[(i+25*a+V)%V].r;
     tmp[i]=.2*z;
    }
    for(int i=0;i<V;i++)(*p)[i].r=tmp[i];
   }
  }
  auto idx=''')
s=s[:s.index('    auto sample=')]+'''    for(int site:{loc,W/2})for(int rad:{1,2,4}){
     Z I{},A{},B1{};double total=0;
     int m=5*d*rad;
     for(int j=-m;j<m;j++){
      int w=(site+j+W)%W;
      double win=pow(cos(tau*j/(4.*m)),16);
      Z osc=root(W/2-w);
      double p=h*win*norm(Rclock[w]);I+=p*osc;total+=p;
      A+=win*Ffield[w];B1+=win*Ffield[w]*osc;
     }
     Z r=I*A*conj(B1);
     printf(" %.17g %.17g %.17g %.17g %.17g",real(I),imag(I),total,arg(r*r),min(abs(A),abs(B1))*.005/d);
    }
'''+s[s.index('    puts("");'):]
Path('modes.cpp').write_text(s.replace('170*d','250*d'))
