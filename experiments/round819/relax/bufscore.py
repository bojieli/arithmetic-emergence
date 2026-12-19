from score import *
evaluate('bufferpaths.txt','buffer.txt')
def raw(p):
 return [s.split() for s in open(p).readlines()[1:]]
ref=[s[-1] for s in raw('paths.txt') if s[0]=='125' and s[2:5]==['6','0','1']]
full=[s[-1] for s in raw('bufferpaths.txt') if s[4]=='125']
assert ref==full
print('matched full',len(full))
z=np.genfromtxt('buffer.txt',names=True)
print('m accepted missed median acceptance among globally beneficial gap distinct Wrms allMax allpass')
for m in np.unique(z['mode']):
 a=z[(z['mode']==m)&(z['sweeps']==100)]
 assert len(a)==128
 print(int(m),np.median(a['accepted']),np.median(a['missed']),np.median(a['accepted']/(a['accepted']+a['missed'])),*[np.median(a[x]) for x in ['gap','distinct','Wrms','allMax']],np.sum(a['allMax']<.01))
print('seeds accepting at least one edit')
for m in np.unique(z['mode']):
 a=z[(z['mode']==m)&(z['sweeps']==100)]
 print(m,(a['accepted']>0).sum(),max(a['accepted']))
