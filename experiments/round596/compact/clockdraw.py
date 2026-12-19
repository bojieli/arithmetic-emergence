from pathlib import Path
import secrets,json,hashlib
rng=secrets.SystemRandom()
p=Path('clock.json')
with p.open('x') as f:
    json.dump(dict(nonce=secrets.token_hex(32),cases=[dict(start=rng.uniform(400,520),step=rng.uniform(.998,1.002),gain=rng.uniform(.8,1.2)) for _ in range(5)]),f,sort_keys=True)
print(hashlib.sha256(p.read_bytes()).hexdigest())
