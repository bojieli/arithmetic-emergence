from score import *
def table(rows):
    for f in rows:
        q=score(Path('data/'+f+'.npz'))
        print('| '+f+' | '+' | '.join([f"{q[k]:.{n}f}" for k,n in [('init50',2),('E50',2),('E100',2),('omega',6),('ang',3),('best',3),('rad',3),('plus',4),('stdR',2)]])+ ' | '+('match' if q['branch'] else 'analog' if q['weak'] else '—')+' |')
if __name__=='__main__':
    table(['native','selected70','selected100','random70','random100','uniform70','uniform100','stand70','stand100','all70','all100'])
    table(['new70','noise70','space70','time70','new50','new40','new30','rnd650','rnd651','rnd652'])
    print('long')
    for t in range(10000,120001,10000):report([Path('data/long70.npz')],t)
