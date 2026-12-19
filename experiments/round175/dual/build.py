from pathlib import Path
s=Path('../../round170/reuse/send.cpp').read_text().replace('wave=.10*sign','wave=atof(argv[23])*sign').replace('30*c*omega*omega','atof(argv[24])*c*c*omega*omega')
s=s.replace(' // Within distance 20 from launch center, only the clock has support.',' // Expand smoothing around the free clock. Require all stencils disjoint from sender pulses.').replace(' int span=21*5*d;', ''' int span=ceil(atof(argv[11])/dt+48+.5);
 if(abs(center-B)+span+2>=27.5/dt)abort();''')
Path('send.cpp').write_text(s)
