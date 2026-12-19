from pathlib import Path
s=Path('simulate.py').read_text().replace('def mass(f):return mu**2*f.mean(2,keepdims=True)','''powerlaw=int(sys.argv[4])
 def mean(f):return f.mean(2,keepdims=True)
 def mass(f):return mu*mean(f)**(powerlaw-1)
 def variation(q,dq):return mu*(powerlaw-1)*mean(q)**(powerlaw-2)*mean(dq)''')
s=s.replace('t*mass(dq)','t*variation(q,dq)').replace('q*mass(q)+F','(2/powerlaw)*mean(q)*mass(q)+F')
assert 't*variation(q,dq)' in s and '(2/powerlaw)' in s
Path('power.py').write_text(s)
