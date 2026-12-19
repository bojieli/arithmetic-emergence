# Can an observer actually collect the readings?

The two R99 readouts survived explicit scheduling along the graph. Each reproduced 600 products and 264 quiet controls. **Collection was much slower than the sample times suggest.** Central availability came 89–305 ticks after A for the full range detector and 82–319 ticks after A for the even mean absolute deviation detector.

The observer has one signed 40-bit word per directed edge per tick, a common clock, memory, exact local operations and known edge directions. A four-edge loop X, Y, inverse X, inverse Y changes the counter by one at the same spatial location. Four loops collect the other four readings without transmitting a counter label. Processing groups of four frames permits pipelining. Local statistics move first toward x = 0 and then along y by strides of five. The scheduled sends satisfied readiness, edge capacity and word width checks.

For 500 measured sites we scheduled 657,315 directed transmissions per 81-frame record, complete by tick 570. For 125 sites the count fell to 166,212 and the deadline to tick 548. The first frame is tick one. These figures include arithmetic measurements alone. The separate gradient record was never routed. This is an additional observer network with idealized local processing. The wave dynamics do not supply that hardware. R101 examines streaming.

Run `python3 run.py` with the R96 aperture binaries and logs and R99 unlabeled results in their original neighboring directories. See `protocol.md` for the slot allocation and integer encoding.
