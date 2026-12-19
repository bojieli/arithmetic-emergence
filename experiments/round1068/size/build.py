from pathlib import Path
s=Path('../../round951/reunion/wave.cpp').read_text()
s=s.replace('double D;', 'double width,lower,upper;').replace('120.','width').replace('120','width').replace('180','lower').replace('300','upper')
s=s.replace(' L=atoi',' width=atof(argv[5]);lower=240-width/2;upper=240+width/2;\n L=atoi')
s=s.replace('   Y.save();','   Y.save(); double grad=plane(n*dt,0);fwrite(&grad,8,1,stdout);')
Path('wave.cpp').write_text(s)
