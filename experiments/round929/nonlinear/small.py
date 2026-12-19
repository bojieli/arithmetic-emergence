from pathlib import Path
import numpy as np
exec(Path('score.py').read_text().split("print('amp")[0])
print('radius, tangent, amplitude=.01 and .0001 minus tangent, 480 and 600 starts')
for r in [24,48,80]:
 def delta(name):
  return rates(diff(f'{name}{r}_0_80_200_2.0_0.125.npz')-diff(f'{name}-10_0_80_200_2.0_0.125.npz'))
 ref=delta('mask')
 print(r,ref,delta('finite.01_')*100-ref,delta('finite.0001_')*10000-ref)
print('radius, even and odd parts of source-only rates, h=1 λ=±1')
for r in [24,48,80]:
 def change(a):
  return rates(diff(f'finite{a}_{r}_0_80_200_1.0_0.125.npz')-diff(f'finite{a}_-10_0_80_200_1.0_0.125.npz'))
 print(r,(change(1)+change(-1))/2,(change(1)-change(-1))/2)
