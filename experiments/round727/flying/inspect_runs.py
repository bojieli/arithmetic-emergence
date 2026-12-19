from pathlib import Path
import csv,numpy as np
def verify():
    expected=set()
    for lane in range(4):
        for row in Path(f'lane{lane}.txt').read_text().splitlines():
            path=Path(f'data{lane}')/('_'.join(row.split())+'.dat')
            assert path.stat().st_size==324000
            expected.add(path)
        assert Path(f'lane{lane}.log').read_text().strip().endswith('DONE')
    assert set(Path('.').glob('data[0-3]/*.dat'))==expected
    print('verified',len(expected))
    for path in sorted(Path('cpu_data').glob('*_.032_*.dat')):
        y=np.fromfile(path,dtype='complex128')
        p=next(Path('.').glob(f'data[0-3]/{path.name}'))
        v=np.fromfile(p,dtype='complex128')
        print('CPU GPU delta',path.stem,np.max(abs(y-v))/1.e-5)
def diagnostics():
    r=np.genfromtxt('gpu.csv',names=True,delimiter=',')
    for m in [0,1,2]:
        s=r[(r['medium']==m)&(r['h']==.008)]
        print('medium',m,'peak half speed drift',max(abs(s['v_first']-s['v_last'])),'rate drift',max(abs(s['rate_first']-s['rate_last'])))
        for k in (1,2):
            p=s[(s['k']==k)&(s['width']==10)]
            pair=p[abs(p['winding'])==.8]
            rest=p[p['winding']==0][0]
            print('parity',m,k,'speed sum',pair['v'].sum(),'rate diff',np.ptp(pair['rate']),'rest',rest['v'],rest['rate'])
            for ik in (.4,.8):
                y=p[p['winding']==ik][0]
                print('at',ik,'v',y['v'],'rate',y['rate'],'ratio',y['rate']/rest['rate'],'finite ratio',y['rate_exact']/rest['rate_exact'],'plane ratio',y['rate_plane']/(.3594356706798569 if k==1 else .4156269377774533))
                b=s[(s['k']==k)&(s['winding']==ik)&(s['width']==16)][0]
                print('width correction',y['correction'],b['correction'])
    for w in [10,16]:
        for m in (0,1,2):
            for h in [.032,.016,.008,.004]:
                s=r[(r['medium']==m)&(r['width']==w)&(r['h']==h)&(r['winding']==.8)]
                if not len(s):continue
                print('summary',w,m,h,*[f'{max(abs(s[q])):.7f}' for q in ['dv_series','dr_series','rate_error_corrected']])
if __name__=='__main__':verify();diagnostics()
