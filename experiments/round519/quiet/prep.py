from pathlib import Path
s=Path('../../round508/reunion/scalar.cpp').read_text().replace('N=round((T+60)/h)','N=round(600/h)').replace('for(int n=0;', '''vector<double> damp(N,1.);
 for(int i=0;i<N;i++)damp[i]=exp(-dt*.25*pow(fmax(0.,(i*h-400)/200),3));
 for(int n=0;''').replace('p[i*25+j]+=','p[i*25+j]=damp[i]*(p[i*25+j]+').replace('force*(a[j]-avg));','force*(a[j]-avg)));')
s=s.replace('double F=0,G=0;', 'double F=0,G=0;').replace('double t=n*dt-j*S','double t=n*dt-j*S')
s=s[:s.index('    double F=0')] +'''    double F=0,G=1;
    if(n*dt<120)F=2*pow(sin(M_PI*n*dt/120),2)/120;
'''+s[s.index('    for(int i=0;i<N-1;i++'):];Path('rest.cpp').write_text(s)
