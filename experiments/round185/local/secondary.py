from acquire import *
configs={
 'pivot':([0],[0],[0,5,10,15,20]),
 'cross':([0,5,10,15,20],[0,1,2,3,4],[0,5,10,15,20]),
 'small':([0],[0],[20,0,5]),
 'offset':([0],[5],[0,5,10,15,20])}
def decoder(selection):
 code=Path('blind.py').read_text()
 cells=sorted(set(sum(selection,[])))
 choices=[[cells.index(j) for j in group]for group in selection]
 x=code.index('  values=');y=code.index(' A*=',x)
 code=code[:x]+f'''  ia,ib,iv={choices}
  def avg(g):return [sum(z)/len(g) for z in zip(*(sites[i] for i in g))]
  def first(g):return .4*sum(x*r for x,r in zip(avg(g),roots))
  k=roots[j%5]
  A+=h*first(ia);B+=h*k*first(ib);V+=h*k*(sum(avg(iv))*.2)
'''+code[y:]
 return cells,code
if __name__=='__main__':
 pred={}
 for name,selection in configs.items():
  sensor,code=decoder(selection)
  with tempfile.TemporaryDirectory()as t:
   out=subprocess.check_output([sys.executable,'-I','-S','-c',code],input=json.dumps(list(inputs(sensor))).encode(),cwd=t)
   pred[name]=json.loads(out)
 b=json.dumps(pred,separators=(',',':')).encode()
 Path('secondary.json').write_bytes(b)
 Path('secondcommit.sha256').write_text(sha256(b).hexdigest()+'  secondary.json\n')
