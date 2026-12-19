from pathlib import Path
s=Path('../../round987/adjoint/adj.cpp').read_text()
s=s.replace('obs(2*N','obs(5*N').replace('pulls[2]','pulls[5]').replace('K(2,V','K(5,V').replace('B(2,V','B(5,V').replace('j<2;j++','j<5;j++')
Path('adj.cpp').write_text(s)
s=Path('../../round987/adjoint/source.py').read_text().split('if __name__')[0]
s=s.replace("file=f'../../round984/stretch/", "file=f'../../round984/stretch/").replace('    for s in [1,2,3]:','    for s in []:')
s=s.replace("return out[:,:2177]","return out[1,:2177]-out[0,:2177]")
s+="""\nif __name__=='__main__':
    for q in 'lmp':
        obs=[]
        for i in range(5):
            coeff=lambda q: np.eye(5)[i]
            obs.append(source(q))
        np.save('obs_'+q+'.npy',obs)
"""
Path('src.py').write_text(s)
s=Path('../../round987/adjoint/run.py').read_text().replace('reshape(2,-1)','reshape(5,-1)')
Path('run.py').write_text(s)
