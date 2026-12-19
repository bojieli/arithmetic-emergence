from pathlib import Path
s=Path('../../round142/crop/crop.cpp').read_text().replace('if(fread(&z,sizeof(Z),1,f)!=1)return 5;','if(abs(i/25-W/2-45)<=160&&fread(&z,sizeof(Z),1,f)!=1)return 5;').replace('for(auto &z:*p)if(fwrite(&z.r,sizeof(Z),1,f)!=1)return 7;', 'for(int i=0;i<V;i++)if(abs(i/25-W/2-45)<=160&&fwrite(&(*p)[i].r,sizeof(Z),1,f)!=1)return 7;')
s=s.replace('250*d','600*d')
s=s.replace('  for(int n=rad<0?',Path('init.inc').read_text()+'  for(int n=rad<0?')
s=s.replace('    puts("");',Path('read.inc').read_text()+'    puts("");')
s=s.replace('   R neutral(V);',Path('free.inc').read_text()+'   R neutral(V);')
Path('evolve.cpp').write_text(s)
s=s.replace('     for(int m=0;m<25;m++){\n      int i=w*25+m;','''     if(linear){Rclock[w]=freeR[w];rho[w]=zeta*imag(conj(freeR[w])*freePast[w])/h;}
     else for(int m=0;m<25;m++){
      int i=w*25+m;''')
assert 'Rclock[w]=freeR' in s
Path('evolve.cpp').write_text(s)
