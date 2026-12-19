from pathlib import Path
s=Path('../../round999/common/forward.py').read_text()
s=s[:s.index("sys.argv=")]+"sys.argv=['',q,'loaded','.0625']\nexec(Path('simulate.py').read_text().split('z=np.load')[0])\n"+s[s.index('v=np.load'):]
s=s.replace("f'drive_{q}.npz'","'../../round999/common/drive.npz'").replace("np.load('../../round984/stretch/s3_fields_'+tag+'_1.0_0.0625_4.npz')['a']","np.load('loaded_'+q+'_0.0625.npz')['0.0']")
s=s[:s.index("obs=np.concatenate")]+"obs=np.load('obs_'+q+'.npy')\n"+s[s.index('o=np.einsum'):]
s=s.replace("np.load('parameters.npz')","np.load('../../round994/flat/parameters.npz')")
s+="np.save('variation_'+q+'.npy',p)\n"
Path('forward.py').write_text(s)
