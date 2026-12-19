from pathlib import Path
s=Path('source.cpp').read_text().replace('const double B','const double B').replace(',m[2]','; double m[2]')
s=s.replace('double dt=h/4;', '''double L=atof(argv[4]),dt=min(h/4,1/(16*L))/atoi(argv[5]);m[0]*=L;m[1]*=L;''').replace('i*h/12','i*h*sqrt(L)/12').replace('lround(.25/dt)','lround(.25/(L*dt))')
Path('slow.cpp').write_text(s)
