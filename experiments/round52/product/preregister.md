# Prospective R52 product-transport test

Recorded before any R52/product field output. Earlier work on the axial-only log field demonstrated that a calibrated reference can still decode a label from a dispersed tail. The new question is whether a label is accessible where a moving observer expects the actual packet and whether its motion uses the same graph operations as the multiplication.

Use the real R52 log field with H=1, h=.2, p=5, inverse timestep 5, axes X,Y,W, periodic 300×120×300 spatial microgrid, v=.35 along X or W, ε=.004 and matched launch as specified by the unispeed study. Long symmetric hops by 5 at coefficient 1 and nearest hops at .25. Compare the following mechanisms, changing the launch's neutral speed and Harper frequency consistently.

1. Coupled baseline as above.
2. Disable nearest hops, retaining long hops by 5 and the same preparation and readout operations. Internal texture fixed to baseline, although the eigenvector is then degenerate.
3. Replace long stride by 4, the nearest smaller coprime stride. Retain nearest coefficient .25, graph action, h and timestep. The neutral c² becomes .65 and the k=0 magnetic gap uses 1.25 times the same Harper eigenvalue because ±4 aliases ∓1 in the magnetic cell.
4. Flat Y twist, stride 5, nearest coefficient .25, spatially constant cell. Rectangle words are then identities.

Evolve the common operand-free reference and the actual rectangle-transformed field independently from both initial samples. Use all 25 ordered signed pairs −2..2, collapsing only identical shift permutations by walking the word. In each case use a fixed readout with two summed intensity-difference channels between signal and reference, one routed through the unit square, and the same nearest-ideal-template decoder as in round 49. No per-label template fitting or time selection.

Primary T=120. Record at multiples of 10. For a transport pass require (i) all 25 predictions correct, (ii) >50% of total non-neutral power within a radius-6 sphere centered at the prescribed motion vT modulo the box, (iii) that sphere holds >25% of initial global tag power in absolute terms, and (iv) unwrapped tag center displacement within 10% of vT. Also check the corresponding energy motion, tag retention over the whole box, and recovery at launch. A tag label recovered only globally or in a dispersed tail fails. Include a one-channel control. Report the absolute normalized-channel margin. If an arm sees zero tag power it fails even if a tie predicts correctly. Compare low-momentum Bloch curvature in both sectors to test the role of the long-hop transport channel. This experiment measures a pre-encoded relative word with an external coherent reference and does not generate multiplication spontaneously.
