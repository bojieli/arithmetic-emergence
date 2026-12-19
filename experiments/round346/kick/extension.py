from gentle import jobs,execute
ex={}
for d in [4,6]:
    for s in ['rest','10-16']:
        k=list(jobs(d)[f'gentle{d}-{s}'])
        k[4:6]=400,32
        ex[f'long{d}-{s}']=tuple(k)
ex.update(jobs(6))
if __name__=='__main__':execute(ex)
