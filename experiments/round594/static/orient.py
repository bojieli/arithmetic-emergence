from weakchange import P
import sys,glob
sys.path.insert(0,'../../round486/mixed')
import finish as F
old=F.dense
for n in sorted(glob.glob('alt_*_1000_4.npz')+glob.glob('../../round494/moving/raw*.npz')):
 F.dense=lambda k:P@old(k)@P.T if k%5==0 and n.startswith('alt') else old(k)
 for sign in (-1,1):
  try:F.setup(n,sign)
  except ValueError as e:print(e)
