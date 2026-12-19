import hashlib,json,secrets,math
from pathlib import Path
rand=secrets.SystemRandom()
def draw():
    r=rand.uniform(.3,1.1)
    theta=rand.uniform(0,2*math.pi)
    return [r*math.cos(theta),r*math.sin(theta)]
def sample_distance():
    while True:
        d=rand.uniform(262,288)
        if abs(d-280)>=1 and not d.is_integer():return d
ds=[sample_distance() for i in range(5)]
with open('sealed.json','x') as f:
    json.dump(dict(cases=[dict(distance=d,start=rand.randint(400,520),gain=rand.uniform(.8,1.2),left=draw(),right=draw()) for d in ds],nonce=secrets.token_hex(32)),f,sort_keys=True)
print(hashlib.sha256(Path('sealed.json').read_bytes()).hexdigest())
