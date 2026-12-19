from calc import *
def generate():
 out={}
 for d in (1,2,3):
  bank={str(R):calc(r['ref'],R,d) for R in range(36,81)}
  queries={}
  for R in ({1:[37,79],2:[37,43],3:[36]}[d]):
   queries[str(R)]={tag:calc(tag,R,d) for tag in tags}
  out[str(d)]=dict(bank=bank,queries=queries)
 Path('phasebank.json').write_text(json.dumps(out))
if __name__=='__main__':generate()
