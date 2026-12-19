import sys,subprocess as sp,os,time,json
from pathlib import Path
for item in sys.argv[1:]:
 typ,N=item.split('_');N=int(N)
 T=600 if typ=='period' else 800
 args=[N,16,(.125 if typ=='fine' else .25),T,2,int(typ not in ['period','big','giant']),0,(4 if typ in ('strong','giant') else 3)**.5,0,.5,20]
 exe='sim' if typ=='period' else typ
 print('start',time.time(),item,flush=True)
 with open(item+'.txt','w') as g:sp.run(['./'+exe,*map(str,args)],stdout=g,check=True,timeout=max(1,float(os.environ['END'])-time.time()))
 Path(item+'.json').write_text(json.dumps(dict(args=args,exe=exe)))
 print('finish',time.time(),item,flush=True)
