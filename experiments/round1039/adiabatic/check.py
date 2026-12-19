from score import *
for q in ['W','414']:
    a,c=[np.load(f'freq_{q}_{key}.npz')for key in ('6400_0.0013','4800_0.0018')]
    for r in (['W'] if q=='W' else ['414','200']):
        for signal in ['wide','probe','zero']:
            if signal=='zero'and r=='200':continue
            b=inputs(r,'wide' if signal=='probe'else signal)[1]
            if signal=='probe':
                b=.0031655*np.sin(np.pi*np.clip((np.arange(2185)-420)/512,0,1))**6
            u=calc(b,a);v=calc(b,c)
            print(r,signal,'c',coeff(u),coeff(v),'change in integral and age RMS microtime',np.sqrt(((u-v)**2).mean(1))*1e6)
