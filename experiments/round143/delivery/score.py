from pathlib import Path
exec(Path('original.py').read_text().split('out={}')[0].replace('.6 if k==2 else 4.', '[1.,.6,1.6][k]').replace("['primary','forward','compact']","['normal','short','long']"))
from collections import Counter
def passing(z,k='normal',ch=0):
 u=z[k][ch]
 if z['want']==5:return u['active']==0
 return (u['label']==z['want'] and u['wrong']==0 and u.get('retained',False) and z['minSlack']>=0 and z['minAngle']>0 and max(map(abs,z['speed']))<1 and max(u['available']['ageError'],u['report']['ageError'])<=.01)
def study(rows):
 out=[]
 for R in sorted(set(j[-1]for j,r in rows)):
  ref=angle(next(r for j,r in rows if j[-1]==R and j[4]==0))
  assert all(x<y for x,y in zip(ref,ref[1:]))
  cases=[summarize(j,r,ref)for j,r in rows if j[-1]==R]
  out+=cases
  for k in ['normal','short','long']:
   for ch in [0,1]:
    count=Counter()
    for z in cases:
     u=z[k][ch];expected=z['want']
     if expected==5:
      count['silent'if passing(z,k,ch)else 'false']+=1;continue
     count['pass'if passing(z,k,ch)else 'failed']+=1
     count['correct']+=u['label']==expected
     count['wrong_calls']+=u['wrong']
     if ch==0 and k=='normal':
      print(R,z['job'][2:4],expected,u['label'],u.get('source',{}).get('time'),u.get('report',{}).get('time'),*[round(u.get('report',{}).get(a,0),6) for a in ['charge','intensity','ageError']],u['wrong'],passing(z,k,ch))
    print(R,k,ch,count)
 return out
if __name__=='__main__':
 import sys
 f=sys.argv[1]
 Path(f+'_score.json').write_text(json.dumps(study(json.load(open(f+'.json'))),indent=1))
