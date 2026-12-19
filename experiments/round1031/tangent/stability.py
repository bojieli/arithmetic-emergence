from pathlib import Path
s=Path('calibrate.py').read_text().split("if __name__")[0]
exec(s.replace("d=.00002","d=.00001"))
C=np.load('cal4.npy')
for k,q in enumerate('lmp'):
 X=calibration(q)
 print('relative coefficient change',q,np.linalg.norm(C[k]-X,axis=1)/np.linalg.norm(C[k],axis=1))
