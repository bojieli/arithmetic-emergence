from pathlib import Path
s=Path('original.cpp').read_text()
s=s.replace('double(y*d.m)/N','double(w*d.m)/N').replace('basis[j]=2.*conj(h)/(5.*N);','basis[j]=2.*polar(d.v[x],-2*M_PI*z*d.r/5)/(5.*N);')
a=s.index('   vector<Z> Cw')
b=s.index('\n  }\n }\n return result;',a)
s=s[:a]+'''   vector<Z> Cw(N),Pw(N);vector<double> mw(N),bw(N);
   for(int j=0;j<A;j++){
    int w=(j%V)/(5*N);
    Cw[w]+=basis[j]*q[j];Pw[w]+=basis[j]*p[j];mw[w]+=q[j]/(25.*N);
   }
   for(int w=0;w<N;w++){
    double l=0.;
    for(int hop:{-5,-1,1,5})l+=(abs(hop)==1?k:1.)*(mw[w]-mw[(w+hop+N)%N]);
    double v=mw[w]-l/C;bw[w]=v/sqrt(1+v*v);
   }
   Z coeff=0.;
   for(int w=0;w<N;w++){
    double current=0.;
    for(int hop:{-5,-4,-1,1,4,5}){
     double neutral=abs(hop)==1?k:abs(hop)==5?1.:0.;
     double bond=!d.law?neutral:abs(hop)==1?.8*k:abs(hop)==4?.2*k:0.;
     int j=(w+hop+N)%N;
     current+=.1*hop*(neutral-gam*bond*(bw[w]+bw[j]))*imag(conj(Cw[w])*Cw[j]);
    }
    double density=imag(conj(Cw[w])*Pw[w])/.2;
    coeff+=polar(2./N,-2*M_PI*w/N)*(current/density);
   }
   result[h==79]=coeff;'''+s[b:]
Path('direct.cpp').write_text(s)
