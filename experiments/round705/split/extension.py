from pathlib import Path
s=Path('test.cpp').read_text().replace('1140/h','1540/h').replace('820/dt','1120/dt')
s=s.replace('  if(width>0)for(int i','''  for(int cycle=0;cycle<2;cycle++){
  double factor=cycle?atof(argv[6]):1;
  tt=260+width-t+cycle*300.;
  if(width>0)for(int i''').replace('if(abs(tt)>=r+width){inc[i]=drive[i]=0;continue;}','if(!cycle)inc[i]=drive[i]=0; if(abs(tt)>=r+width)continue;').replace('inc[i]=-.75','inc[i]+=factor*(-.75)').replace('drive[i]=.5*m/r;','drive[i]+=factor*.5*m/r;\n  }')
Path('pair.cpp').write_text(s)
