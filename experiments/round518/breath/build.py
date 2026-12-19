from pathlib import Path
s=Path('../../round503/late/run.py').read_text()
s=s.replace("d=np.load('../r494/'+family+'.npz')","d=np.load(family+'.npz');eps=float(sys.argv[3])")
s=s.replace("name=f'{family}_{mode}_","name=f'{family}_{mode}_{eps}_")
s=s.replace(" print(name,'ready'",''' for i in range(0,125,5):
  block=X[:,i:i+5]
  mean=block.mean(1)
  for j in range(5):
   block[:,j]+=eps*(block[:,j]-mean)
 print(name,'ready' ''')
s=s[:s.index('for cfg in')]+"""run(2100,float(sys.argv[4]),float(sys.argv[5]),70)
"""
Path('breath.py').write_text(s)
