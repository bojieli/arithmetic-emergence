from pathlib import Path
s=Path('../../round685/cycles/pulse.cpp').read_text()
start=s.index('double rates[2]')
end=s.index('for(int l=0;l<2;l++){',start)
s=s[:start]+'''double Y[2]={},phases[2];
 for(int r:{0,1,-1,4,-4,5,-5,6,-6,9,-9,10,-10,11,-11,14,-14,16,-16})
   fwrite(x+(A+r)*C,sizeof(double),C,stdout);
 '''+s[end:]
start=s.index('rates[l]=')
end=s.index('double ang',start)
s=s[:start]+s[end:]
s=s.replace('printf(" %.12g %.12g %.12g",Y[l],rr,ii);','phases[l]=ang;')
s=s.replace('printf(" %d %.12g %.12g\\n",event,rates[0],rates[1]);','double tag[5]={Y[0],Y[1],phases[0],phases[1],double(event)};fwrite(tag,sizeof(double),5,stdout);')
s=s.replace(',pr=0,pii=0','').replace('pr+=re[l][k]*v[b*C+k];pii+=im[l][k]*v[b*C+k];','')
Path('pulse.cpp').write_text(s)
