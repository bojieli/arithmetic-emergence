from design import design,lam
def jobs():
    rows={}
    for mode,amp in (('strong',70),('weak',.2),('low',.2)):
        for g,operator in [(0,1),(1,1),(-1,1) if amp==70 else (1,0)]:
            c=config(0,.001*g,2,400,amp)
            if mode=='low':
                c.update(design(1,.16))
                c.update(top=False,eigen=c['base']+lam(.16))
                c.pop('predicted');c.pop('curvature')
            c.update(filter=operator)
            rows[f'{mode}_{g}_{operator}']=c
    return rows
if __name__=='__main__':
    subprocess.run(['shasum','-a','256','-c','protocol.sha256'],check=True)
    for name,c in jobs().items():
        if not Path(name+'.txt').exists():launch({name:c})
