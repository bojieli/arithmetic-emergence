import sys
sys.path.insert(0,'../../round957/volume')
from score import center
src=open('score.py').read().replace('x=demod(a[:,3]/c,a[:,6])[0]',"""v=np.load(f'{tag}_{q}200_.04_720_2.vol.npy')
  assert v.shape==(721,25,241)
  x=demod(center(v,[28,36,42][j],2)/c,a[:,6])[0]""")
exec(src)
