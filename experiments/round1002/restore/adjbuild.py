from pathlib import Path
s=Path('../../round994/flat/adj.cpp').read_text().replace('L=2429','L=2817').replace('obs(5*N','obs(6*N').replace('pulls[5]','pulls[6]').replace('K(5,V','K(6,V').replace('B(5,V','B(6,V').replace('int j=0;j<5;j++','int j=0;j<6;j++')
Path('adj.cpp').write_text(s)
s=Path('../../round994/flat/src.py').read_text().split('if __name__')[0]
s=s[:s.index('def trace')]+"""def trace(q,s):
    return {'a':np.load(f'loaded_{q}_0.0625.npz')['0.0']}
"""+s[s.index('def derivative'):]
s=s.replace("return out[1,:2177]-out[0,:2177]","return out[:,:2177]")
s+="""
if __name__=='__main__':
    for q in 'lmp':
        obs=[]
        for i in range(5):
            coeff=lambda q: np.eye(5)[i]
            raw,corr=source(q)
            if i==0:obs.append(raw)
            obs.append(corr-raw)
        np.save('obs_'+q+'.npy',obs)
"""
Path('localobs.py').write_text(s)
s=Path('../../round994/flat/run.py').read_text()
s=s[:s.index("sys.argv=")]+"sys.argv=['',q,'loaded','.0625']\nexec(Path('simulate.py').read_text().split('z=np.load')[0])\n"+s[s.index('obs=np'):]
Path('adj.py').write_text(s.replace('reshape(5,-1)','reshape(6,-1)'))
