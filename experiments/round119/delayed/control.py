from analyze import *
records={}
for key in ['main','off','reverse']:
 for row in json.loads(Path(key+'.json').read_text()):records[key,row['d'],row['mode']]=row
results={}
for d in (32,40,48):
 out={}
 for field in ('phase','slope','centroid'):
  a,b,c=[records[key,d,1]['paired']['mean'][field] for key in ['main','off','reverse']]
  even=.5*(a+c)-b
  out[field]=dict(positive=a,zero=b,reverse=c,even=even,zero_fraction=b/a,scaled=even*d**(1 if field=='phase' else 2))
 results[d]=out
 print(d,out)
Path('distance.json').write_text(json.dumps(results,indent=1))
