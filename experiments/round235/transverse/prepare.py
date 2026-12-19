from pathlib import Path
s=Path('original.cpp').read_text().replace('basis[j]=4.*B*conj(h)/(5.*N*N);','basis[j]=2.*conj(h)/(5.*N);')
a=s.index('   long double a=0.')
b=s.index('\n  }\n }\n return result;',a)
s=s[:a]+'''   vector<Z> Cw(N);
   for(int j=0;j<A;j++)Cw[(j%V)/(5*N)]+=basis[j]*q[j];
   double coeff=0.;
   for(int w=0;w<N;w++){
    double current=0.;
    for(int hop:{-5,-1,1,5})current+=.1*hop*(abs(hop)==1?k:1.)*imag(conj(Cw[w])*Cw[(w+hop+N)%N]);
    coeff-=2*sin(2*M_PI*w/N)*current/N;
   }
   result[h==79]=Z(coeff/(d.im*d.amp*d.amp/.2),0.);'''+s[b:]
s=s.replace('out[a*4][t]-out[a*4+1][t]-out[a*4+2][t]+out[a*4+3][t]', 'out[a*4][t]-out[a*4+1][t]+out[a*4+2][t]-out[a*4+3][t]').replace('4*gam*jobs[a].amp*jobs[a].amp','4*gam*jobs[a].amp')
Path('direct.cpp').write_text(s)
p=Path('original.py').read_text().replace("for x in json.loads(Path('predictions.json').read_text())['check']:","for x in [one(1,r,m,20,[8])[0] for r in (0,1,2) for m in (2,4)]:")
Path('launch.py').write_text(p)
