# Reproduction, limits and source guide

Open synthesis/index.html locally to read the paper and vary the return gate. The manuscript without the interactive element is manuscript.md. The main derivation and separate appendices are also supplied as Markdown. The supplement preserves the internal reviewers' original qualifications. The general prime-power proof in Section 6 supersedes the partial coverage in Appendix B.

Run the following from the extracted synthesis directory with Python 3.10 or later. No third-party Python packages are needed. Node.js is optional for the interactive logic checks. Pandoc with MathML support rebuilds the HTML. Add the --pdf option to build.py to regenerate the PDF using XeLaTeX.

    python3 reproduce.py
    node demo.cjs
    python3 build.py

The testing script rewrites generated JSON outputs. The archived log records file-hash comparisons on a repeat run. Randomized fixtures use fixed seeds. Exact arithmetic tests assert identities; a hash change across platforms is a reason to inspect the changed fixtures. The SHA256SUMS file lists archived contents before reproduction. Six small earlier outputs are supplied outside synthesis so the stated historical comparisons can be checked directly. These are context, not fresh physical experiments.

|File|Question and validation|
|---------------------|--------------------------------------------------------------|
|quotient.py|How many predictive and reusable classes survive all contexts? Partition refinement for the ring and one-bit shear sensor.|
|fast.py|Dimension three. All invertible matrices for q=2,3. For each other q, 96 randomly sampled invertible matrices plus six permutations. Checks all operand pairs through q=6 and 30 sampled pairs thereafter per enabled configuration. For each pair a third input is sampled. Counts include repeated configurations if sampled.|
|test.py|Slower alternative to fast.py, with direct commutator comparison on every candidate pair. Its archived validation.json agrees byte-for-byte with fast.json. Optional, excluded from routine reruns.|
|dimension.py|Different implementation using first-column orbit spans, reduction by prime and lifting by prime power. Checks three nested products for each enabled configuration.|
|blind.py|Unlabelled permutation search with no designated unit. Nested checks reuse the result without decoding. The target is supplied to the grader only.|
|integral.py|Builds two literal words over integer matrices. Checks equality with unbounded Python arithmetic.|
|boundary.py|Verifies the perfect-normal-closure counterexample by finite group enumeration.|
|precision.py|Validates the prime-power lifting bound against perturbed product polynomials.|
|independent/closure.py|Exhausts all overgroups of the upper shears in the two small fields via double cosets.|
|probes.py|Checks the sharp one-bit detection example at q=2 through 15 by exhaustive enumeration of the only two relevant coordinates.|
|evidence.py|Cross-checks the earlier numerical comparisons, blind search and sample totals against the supplied output files.|
|demo.cjs|Checks all 76,696 demo input pairs and reuse actions with a simulated DOM, including the uniform accuracy display. No physical electronics or real browser rendering is tested.|

**Scope.** The derivations and code received internal parallel checks. They have not been externally peer reviewed. The controls are purposefully structured. Searches operate on exact finite tables. There is no claim that finding a code is unique, that a natural physical system supplies the gates unaided, that noisy devices have uniformly bounded errors for deep expressions, or that any formula establishes an origin of mathematics or spacetime.
