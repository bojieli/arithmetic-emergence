import hashlib,json,secrets,math
from pathlib import Path
rand=secrets.SystemRandom()
while True:
    r=rand.uniform(.3,1.1)
    theta=rand.uniform(0,2*math.pi)
    a=r*complex(math.cos(theta),math.sin(theta))
    if .3<=abs(a)<=1.1 and a not in (.36+.48j,.6-.8j):break
with open('sealed.json','x') as f:
    json.dump(dict(real=a.real,imag=a.imag,nonce=secrets.token_hex(32)),f,sort_keys=True)
print(hashlib.sha256(Path('sealed.json').read_bytes()).hexdigest())
