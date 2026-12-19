from pathlib import Path
B=1024*366*8
for n in (400,600):
 with open(Path('../../round82/shell')/f'{n}.bin','rb') as f:
  old=f.read(B)
 with open(f'{n}.bin','rb') as f:
  f.seek(B*3)
  sample=f.read(B)
 assert len(old)==len(sample)==B
 assert old==sample
 print(n,'Tuned initial 8192 post-ramp ticks reproduce R82')
