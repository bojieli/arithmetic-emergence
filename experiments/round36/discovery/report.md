# What can an observer learn from endpoint equality?

The simulator accepts a sequence of two moves and their inverses from a reset state. It returns a consistent opaque random token for the endpoint. The observer receives no coordinates, counter values, period, product formula or supplied rectangular path. It knows the inverse pairs and can test equality exactly. We designed the search to look for short finite-order operations commuting with both moves, so this is constrained discovery.

## Procedure

Enumerate reduced sequences of lengths one through four. Reject the identity. Test commutation after the empty sequence and each single move. Search for return in at most twenty repetitions. For a successful candidate C, try to exchange adjacent moves of opposite types by appending some number of copies of C. Learn the four signed exchange costs on the five starts. At prediction time cancel inverse pairs and sort a new sequence using the learned exchange costs. Predict equality with the sorted sequence followed by the resulting power of C. The scorer runs both paths. It checks a predicted equivalence, without requiring the decoder to predict a random identifier.

For periods 7, 12 and 17 the search used 256, 271 and 286 distinct training queries. It found X Y X inverse Y inverse. Passing a block of a moves through b moves requires one exchange for each pair. This gives the signed product modulo the discovered period by accumulation. The decoder uses integer counting and modular reduction. It does not derive counting from raw experience.

## Held-out tests and ambiguity

At each period we checked 484 signed rectangles with both side magnitudes from 5 through 15 and 1,000 random 96-move sequences. All predictions held. The random sequences are shared across periods. The search abstained on commuting moves and on a simulator where the increment on Y depends only on the parity of X.

In a fourth simulator Y increments the counter by one extra unit at horizontal position 9. The code checks equality of **every training query and answer** with the ordinary simulator, using matched random tokens. Yet this rule violates 18, 20 and 22 rectangle predictions and 120, 124 and 124 random predictions respectively. The observed training data cannot establish uniformity away from the sampled region. No finite set of finite walks can exclude all such remote alterations on an infinite grid.

Run python3 run.py. The inputs are exact resettable operations. Whether physical sensors alone supply this information remains open.
