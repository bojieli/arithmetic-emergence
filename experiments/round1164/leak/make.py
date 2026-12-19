from pathlib import Path
s=Path('../../round1160/cycles/cycle.cpp').read_text().replace('int both','double both').replace('double dt){','double dt,double theta){').replace('  b[i][j]=','  if(j==K)a[i][j]*=polar(both,theta);\n  b[i][j]=',1).replace('%.2f %d %d','%.2f %.17g %d').replace('atoi(argv[3])','atof(argv[3])').replace('atof(argv[5]))','atof(argv[5]),atof(argv[6]))')
Path('leak.cpp').write_text(s)
