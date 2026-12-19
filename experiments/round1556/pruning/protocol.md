# Can staged neighbor selection retain the missing edges?

Sections 1 and 2. Sharing the spatial coefficient in R1555 reduced accepted fine-grid graphs to 31/40. The original eight-candidate screen missed 74 true directed entries across the eight weakest cases. A later fit cannot reliably recover an edge removed from both columns. Retain R1553's initial symmetric ranking and independent local spatial fits. Fit successively on 32, 16 and 8 candidates, reranking symmetrized coefficients after each step. Retain the four-neighbor test, .1 margin, symmetry, positive refitted spatial coefficients and force estimation from the final graph. Inspect missed candidates at each stage without supplying labels to the estimator.

Use all 40 high-noise fine-grid R1334 cases. Predict at least six exact accepted graphs out of eight at .3125, no wrong acceptances and no lost passes at the other strengths. This is a retrospective test on weak excitation.
