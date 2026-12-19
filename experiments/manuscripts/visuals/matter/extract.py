from pathlib import Path
s=Path('../../../round1087/angular/angular.cpp').read_text()
s=s.replace('q[j+i]=u[j+i]*(2+u[j+i]*ir[i]);','q[j+i]=u[j+i]*(freewave?2.:2+u[j+i]*ir[i]);')
s=s.replace('F=1+a[i]*ir[i]','F=freewave?1.:1+a[i]*ir[i]')
s=s.replace('double E[3]={}', 'double profile[300]={};double E[3]={}')
s=s.replace('double speed=(d[i]', 'profile[i-1]+=energy;\n                double speed=(d[i]')
s=s.replace('if(read){\n        printf','if(read){\n        fwrite(profile,8,300,stderr);\n        printf')
Path('energy.cpp').write_text(s)
