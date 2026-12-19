from pathlib import Path
def extend(file):
 s=Path(file+'.py').read_text()
 if file=='open':
    s=s.replace("    if validate:\n        phi", """    edge=src['r'][-1]
    mask=r>edge
    X[0,:,:,mask]=(src['X'][-1].mean()-1)*edge/r[mask,None,None]
    X[1,:,:,mask]=0.
    if validate:
        phi""").replace('[(300,1,.05),(450,1,.05)','[(450,1,.05)').replace("name=f'{style}", "name=f'tail_{style}")
 else:
    s=s.replace(' c=polarity',""" r=np.arange(n+1)*h;edge=src['r'][-1]
 mask=r>edge
 X[0,mask]=(src['X'][-1].mean()-1)*edge/r[mask,None,None]
 X[1,mask]=0.
 c=polarity""").replace('[300,450]','[450]').replace("out=Path(f'scalar_", "out=Path(f'tail_scalar_")
 Path('extended'+file+'.py').write_text(s)
for file in ['scalar','open']:extend(file)
