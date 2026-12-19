"""Check headers of live local raw outputs against a separate stencil computation."""

import struct
import sys

from energy import energy

for line in sys.stdin:
    tag, hx = line.split()
    v = {"rest": 0.0, "axial": 0.3, "wide": 0.5}[tag]
    a = struct.unpack("<d", bytes.fromhex(hx))[0]
    print(tag, "measured E", a, "predicted E", energy(v,.5), "relative", a / energy(v,.5) - 1)
    assert abs(a / energy(v,.5) - 1) < 1e-10
