# How much transverse information carries a product?

**Five of the 25 transverse positions were sufficient to recover all 25 first products at t=29.4.** The successful readout averaged the neutral field across the central row and measured both phase references at the intersection (0,0). It needed no values from the other 20 positions and reconstructed no missing samples. A single position gave 13 correct answers, and a three-position segment gave 21. Five is an upper bound on the required sensor count for this trial. A minimum has yet to be proved.

The original row-average prediction failed in a revealing way. Averaging all three projections across the row erased the B reference for b≠0, leaving only the five b=0 answers. In the charge-one linear subproblem B carries the transverse phase $\exp(2\pi i x(b-y)/5)$. At y=0 its sum in x vanishes unless b=0. At x=0 this factor is unity. An auxiliary protocol froze the corrected five-position detector during acquisition before inspecting frames. The predicted cancellation and its limits are derived in [methods.md](methods.md).

## Evidence from shuffled held-out trials

The fresh set contained one noisy launch per ordered input with randomized phases, every missing-input configuration and three disabled-coupling controls. The decoder received no labels, masks, seeds, phases or coupling settings. Both prediction files were committed before scoring. The generator and scorer shared the deterministic test design. This is computational blinding with no external custodian.

- All 25 products passed at both neutral thresholds for the corrected row, the nine-position cross and the full tile. All eleven omissions and three disabled-coupling controls were silent for every readout.
- Moving only the B reference to (1,0) changed the output to $ab-b$ modulo five on every active trial, exactly the shift predicted by the transverse phase. Rotating the A reference by one fifth-turn instead added one to each answer.
- Taking V from three consecutive positions centered on (0,0) gave four wrong answers even with both references taken at the origin. These were precisely the pairs with both inputs in {2,3}. All four were above the stricter amplitude threshold. Raising that threshold cannot resolve this phase error.
- On the five-position corrected row the smallest active neutral amplitude was $8.36\times10^{-8}$ and the largest control amplitude was $1.49\times10^{-13}$. The least doubled-phase margin was .4666 of a bin, with .5 the maximum possible. With the stricter gate, simultaneous additional errors below $2.54\times10^{-9}$ in every measured normalized scalar are sufficient to preserve all decisions on these frames under exact arithmetic. See bound.txt and methods.md.
- Peak physical displacement was .37624 or less. An independent replay of the original R178 C++ projections on one active and one inactive launch agreed with the full-tile Python decision in both cases and with all three coefficient magnitudes within $9\times10^{-19}$. The transverse identity check gave maximum absolute error $1.80\times10^{-15}$ or less.

The sensor still spans one full transverse period in x and uses all five counter entries at each of 73 axial locations. It needs the designated transverse intersection and known observation time. No enclosed detector was simulated and the partial measurement was never used to actuate a second write. This tests the information available at the first read of R178. It cannot establish three-dimensional material confinement or a self-contained observer.

Run `sh replay.sh` to repeat restricted-input decoding and scoring against frames.bin. Run `sh replay.sh --fresh` to regenerate all 39 serial launches and repeat the two original-instrument comparisons. The replay hashes are tied to the original numerical environment. The original candidates are in protocol.md, the amendment in secondary.md, and the corrected five-position readout is called pivot in results.json.

