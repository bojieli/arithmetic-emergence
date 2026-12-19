from pathlib import Path
s=Path('base.cpp').read_text().replace('==11){','==13){')
s=s.replace('L,phase,outmode;double','L,offset,save,outmode;double phase,').replace('%lf%d%d",','%lf%lf%d%d%d",').replace('&phase,&outmode','&phase,&outmode,&offset,&save')
s=s.replace('root(w-W/2+phase)','(root(w-W/2)*polar(1.,delta*phase))')
s=s[:s.index('   if(n%(d/2)==0)')]+Path('read.inc').read_text()+s[s.index('   if(n==250*d)break;'):]
Path('wave.cpp').write_text(s)
