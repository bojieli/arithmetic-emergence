from pathlib import Path
s=Path('../../round680/charge/charge.cpp').read_text()
s=s.replace('double val[20]={}', 'double val[22]={}').replace('ix<20','ix<22')
s=s.replace('val[19]+=', '''val[20]+=.125*dt*dt*(chi-R*w)*f*f;
       val[21]+=.25*dt*dt*(chi-R*w)*f*v;
       val[19]+=''').replace('round(1/dt)','round(.25/dt)').replace('*dt-1)','*dt-.25)')
Path('cart.cpp').write_text(s)
