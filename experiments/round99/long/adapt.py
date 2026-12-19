from pathlib import Path
import re
src=Path('../../round96/core')
ref=Path('../../round97/translation')
def double(s):
 mapping={905:1809,904:1808,452:904,453:905,226:452,113:226,3616:7232,1808:3616,7233:14465}
 return re.sub(r'\b(?:'+('|'.join(map(str,mapping)))+r')\b',lambda m:str(mapping[int(m[0])]),s)
s=double((src/'run.py').read_text().split('def run():')[0])
s=s.replace('if v[0]==\'profile\':',"if v[0] in ('corr','gradient'):continue\n  if v[0]=='profile':")
s=s.replace('p[i]+.32*i','p[i]-p[max(0,i-1)]').replace('(70 if case==3 else 60)','39')
Path('reduce.py').write_text(s)
Path('velocity.py').write_text(double((ref/'velocity.py').read_text()))
s=double((ref/'analyze.py').read_text()).replace('from run import analysis','from reduce import read,analysis')
s=s[:s.index(' prev=[')]+''' assert a==read(f'packet{i}.txt',30)
 limit=904 if i==2 else 0
 if i==2:
  v=read('packet1.txt',30)
  assert all(x[1:]==y[1:] for x,y in zip(a[:limit],v))
''' +s[s.index(' base=analysis'):]
s=s.replace(' out=dict(runs=x)', ''' out=dict(runs=x)
 for i in (0,1):
  if i not in x:continue
  v=[list(map(float,l.split())) for l in (src/f'reference{1-i}.txt').read_text().splitlines()]
  x[i]['early']=compare(read(f'packet{i}.txt',30),v,113)
 w=x[0]['core']['samples'][-1]
 out['forecast_error']=abs(w['J']-.202895634953)
 if 1 in x:out['calibrated']=w['J']<.30 and w['signal']<.25 and all(max(x[i]['early'].values())<.01 for i in (0,1))''')
Path('analyze.py').write_text(s)
