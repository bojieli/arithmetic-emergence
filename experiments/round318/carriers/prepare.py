from pathlib import Path
s=Path('original.cpp').read_text().replace('array<double,2>','array<double,3>').replace('cin>>j[0]>>j[1]','cin>>j[0]>>j[1]>>j[2]')
s=s.replace('j=kw*speeds[m][1];','j=kw*speeds[m][1],p=kw*speeds[m][2];')
s=s.replace('8*(sinc(4*(j-a))','8*(cos(p)*sinc(4*(j-a))').replace('cos(60*(a+b))','cos(p+60*(a+b))').replace('cos(60*(a-b))','cos(p+60*(a-b))')
Path('forecast.cpp').write_text(s)
