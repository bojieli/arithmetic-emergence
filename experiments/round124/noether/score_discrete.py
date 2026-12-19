from config import *
from cases import strength,K,a0
from math import sqrt,pi
import json
c2=.04*(25+K)
observed=json.loads(Path('main.json').read_text())
forecast=json.loads(Path('discrete.json').read_text())
eta=-.001*strength(a0)/(4*pi*c2*40**2)
scores={}
for name,branch in (('reference','lower5'),('upper','upper5'),('width3','lower3'),('width7.5','lower7.5'),('width10','lower10')):
 o=observed[name];p=forecast[branch]
 v=[x-o['velocity'][0] for x in o['velocity']]
 target=[x*eta for x in p['track']]
 assert len(v)==len(target)==41
 x=o['summary']['delta_x']
 scores[name]=dict(velocity_ratio=v[-1]/(p['velocity']*eta),position_ratio=x/(p['position']*eta),
                  trace_error=sqrt(sum((a-b)**2 for a,b in zip(v,target))/sum(b*b for b in target)),
                  quadrature_residual=x-.2*(sum(o['velocity'])-.5*(o['velocity'][0]+o['velocity'][-1])))
 print(name,scores[name])
Path('scores.json').write_text(json.dumps(scores,indent=1))
