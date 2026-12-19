from pathlib import Path
for h,dt in [(1,.025),(.5,.05)]:
 print('grid',h,dt)
 s=Path('predict.py').read_text().split('\nif __name__')[0]
 exec(s.replace('basis_mixed_1_0.05','transfer_mixed_'+str(h)+'_'+str(dt)))
 output(predictions(np.arange(650,656),[1e-6]*2+[3e-6]*2+[3e-5]*2))
