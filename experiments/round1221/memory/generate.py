from pathlib import Path
s=Path('source.cpp').read_text()
s=s.replace('double l=(-X-96)/64;', '''double l=(-X-96)/32;
   bool sine=atoi(argv[12]);double r0=clamp(l,0.,2.);
   double Z=sine?pow(sin(M_PI*r0/2),2):S(l)-S(l-1);
   double V=sine?M_PI/2*sin(M_PI*r0):G(l)-G(l-1);''').replace('(S(l)-S(l-6))','Z').replace('(G(l)-G(l-6))/64','V/32')
s=s.replace('double v=clamp((sqrt(B)*t-pos-96)/64,0.,1.);','''double v=clamp((sqrt(B)*t-pos-96)/32,0.,2.);
   if(atoi(argv[12]))return 1+(ratio-1)*pow(sin(M_PI*v/2),2);
   v=min(v,2-v);''')
Path('memory.cpp').write_text(s)
