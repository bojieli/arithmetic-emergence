from pathlib import Path
s=Path('shell.in').read_text()
s=s.replace('if(argc!=4)','if(argc!=5)').replace(' double Amp=atof(argv[3]);',' double Amp=atof(argv[3]),carrier=atof(argv[4]);')
s=s.replace('env(w+20-c*t,3)+env(w+20+c*t,3)','env(w+20-c*t,3)*cos(carrier*(w+20-c*t))+env(w+20+c*t,3)*cos(carrier*(w+20+c*t))')
s=s.replace('q<3;q++','q<1;q++').replace('64<<q','512<<q')
s=s.replace('for(int d=1;d<=stop-tick;d++){','for(int d=max(1,int((40/c-6)/dt)-(tick-start));d<=min(stop-tick,int((40/c+6)/dt)-(tick-start));d++){')
Path('feedback.cpp').write_text(s)
