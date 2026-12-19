from pathlib import Path
s=Path('../../round487/clock3d/clock.py').read_text().replace("a = ap.parse_args()", """ap.add_argument('--mixed',type=str,default='')
ap.add_argument('--odd',action='store_true')
a = ap.parse_args()""")
i=s.index('        harmonic=cp.cos')
j=s.index('        del r,w',i)
s=s[:i]+'''        harmonic=cp.cos(4*cp.pi*cp.arange(5)/5)
        A=.4*cp.tensordot(harmonic,Xv[0],axes=(0,1))
        if a.mixed:
            mdata=np.load(a.mixed)
            assert abs(float(mdata['w'])-float(d['w']))<1.e-8
            for q in range(5):
                for y in range(5):
                    for z in range(5):
                        for key,v in [('X',Xv),('P',Pv)]:
                            dat=mdata[key][:,q,y,z]-(key=='X')
                            v[y,q,z]=int(key=='X')+w*cp.interp(r.ravel(),cp.asarray(mdata['r']),cp.asarray(dat)).reshape(r.shape)
        for y in range(5):
            theta=2*np.pi*a.ymode*y/5
            for z in range(5):
                Xv[y,:,z]+=a.perturb*(np.sin(theta) if a.odd else np.cos(theta))*harmonic[z]*A
        del A
''' +s[j:]
Path('test.py').write_text(s)
