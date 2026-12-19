from pathlib import Path
for n in (400,600):
 old=(Path('../../round79/compensation')/f'{n}.bin').read_bytes()
 new=(Path('../detuned')/f'{n}.bin').read_bytes()
 long=Path(f'{n}.bin').read_bytes()
 L=2048*81*8
 assert old[3*L:4*L]==new[3*L:4*L]
 for i,j in enumerate([0,3,6]):
  sub=b''.join(new[(j*L+8*(81*t+k)):(j*L+8*(81*t+k+1))] for t in range(2048) for k in (39,41,49,51,59,61))
  assert sub==long[24576*6*8*i:24576*6*8*i+len(sub)]
 print(n,'matched R79 tuned and six-site prefixes for each gain')
