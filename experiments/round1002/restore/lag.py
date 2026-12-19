from score1002 import *
def sensitivity(q,hold,end):
    env={}
    s=Path('localobs.py').read_text().split("if __name__")[0]
    s=s.replace("f'loaded_",f"f'{hold}_")
    s=s.replace('(T>=2096)&(T<=2176)',f'(T>={end+285})&(T<={end+365})')
    exec(s,env)
    obs=[]
    for i in range(5):
        env['coeff']=lambda q:np.eye(5)[i]
        raw,corr=env['source'](q)
        if i==0:obs.append(raw)
        obs.append(corr-raw)
    return np.stack(obs)
rows=[]
for q in 'mp':
    for hold in ['stripped','loaded']:
        ref=sensitivity(q,hold,1811)
        pars=np.column_stack([np.ones(5),np.load('../../round994/flat/parameters.npz')[q]])
        for delay in [0,551,1104]:
            p=np.load(f'shift_{hold}_{q}_{delay}.npy')
            both=np.stack([ref,sensitivity(q,hold,707+delay)])
            y=np.einsum('lm,rmij,ij->rl',pars,both,p[:2177])*3165.5
            print(q,hold,'onset',155+delay,'fixed end vs fixed lag',np.round(y,4))
            rows.append(y)
np.save('matched.npy',np.array(rows).reshape(2,2,3,2,5))
