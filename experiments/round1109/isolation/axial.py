from correction import *
for h in (8,4):
 r=wave(cases['symmetric'][0])['phase']-scalar(2,0,h)
 z=wave(S/'ax2')['phase']-scalar(2,3,h)
 print('forecast axial h',h,'slope ppm',1e6*(fit(z)/fit(r)/s-1),'windows',windows(inverse(r,z)))
