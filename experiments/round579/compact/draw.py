import hashlib,json,secrets,math
from pathlib import Path
rand=secrets.SystemRandom()
def draw():
    r=rand.uniform(.3,1.1)
    theta=rand.uniform(0,2*math.pi)
    return [r*math.cos(theta),r*math.sin(theta)]
while True:
    ds=[rand.choice((260,280,290)) for _ in range(5)]
    if len(set(ds))==3:break
with open('sealed.json','x') as f:
    json.dump(dict(cases=[dict(distance=d,left=draw(),right=draw()) for d in ds],nonce=secrets.token_hex(32)),f,sort_keys=True)
print(hashlib.sha256(Path('sealed.json').read_bytes()).hexdigest())
