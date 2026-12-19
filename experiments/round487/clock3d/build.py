from pathlib import Path
s=Path('../../round476/periodic/periodic.py').read_text().replace('a = ap.parse_args()',"""ap.add_argument('--perturb',type=float,required=True)
ap.add_argument('--ymode',type=int,required=True)
a = ap.parse_args()
assert a.NY==5 and a.rule=='orig' and a.noise==0""")
s=s.replace('        del r,w','''        harmonic=cp.cos(4*cp.pi*cp.arange(5)/5)
        for q in range(5):
            A=.4*cp.tensordot(harmonic,Xv[0,q],axes=1)
            for y in range(5):
                for z in range(5):
                    Xv[y,q,z]+=a.perturb*np.cos(2*np.pi*a.ymode*y/5)*harmonic[z]*A
        del r,w''')
s=s.replace('    for s in range(nsteps + 1):','''    stride=int(round(2/dt))
    samples=cp.empty((1+nsteps//stride,125))
    for s in range(nsteps + 1):
        if s%stride==0:
            samples[s//stride]=X[:,N//2,N//2,N//2]
            if s%int(round(1000/dt))==0 or s==nsteps:
                np.save(a.out+'.tmp.npy',samples[:1+s//stride].get())
                os.replace(a.out+'.tmp.npy',a.out+'.npy')''')
Path('clock.py').write_text(s)
