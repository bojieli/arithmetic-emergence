from analyze import *
def test(key):
 data=fetch(key)
 out=[]
 for t in range(544,601):
  strength=source(data[0],t)
  rows=[profile(data,t,r,j,strength) for r in (56,60,64) for j in range(6)]
  scores=compare(rows)
  out.append(dict(t=t,potential=scores['potential']['point'],inward=scores['inward']['point']))
 result=dict(count=len(out),pass_count=sum(row['potential']<.1 and row['inward']<.1 for row in out),
   maximum=max(out,key=lambda r:r['inward']),minimum=min(out,key=lambda r:r['inward']),
   peak_potential=max(row['potential'] for row in out))
 print(key,result,flush=True)
 return dict(summary=result,windows=out)
if __name__=='__main__':
 paths=sys.argv[1:] or ['matched1300','matched1360','fixed1300']
 for key in paths:Path(key+'-time.json').write_text(json.dumps(test(key),indent=1))
