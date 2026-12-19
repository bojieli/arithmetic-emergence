# What an undirected echo predicts about directed commands

An isotropic point echo can determine the central period within the specified graph family. Predicting the endpoint of a commanded rectangle also requires that the controller applies the same oriented generators throughout space. A local interchange of command labels isolates this assumption exactly.

## Passive measurement and conditional prediction

Use unbounded x, y, w and central z modulo p, starting from the origin. X increments x, Y increments y and adds x to z, W increments w. With A the sum over the six signed steps, the measured sequence is the diagonal of $T_t(A/6)$ multiplied by $6^t$ for ticks 0 through 20. Direct integer wave propagation drops sites whose base distance prevents return by tick 20. The decoder compares this trace with the unbounded-center reference from the sibling returns calculation. It uses the first differing tick and its excess, matching the exact shortest-loop formula. It receives no command outcomes as input.

The tested periods were 5 through 13, then 16, 18, 20, 21, 24, 25 and 26. The decoder recovered the first 15 and abstained on 26. Every period above 25 produces the reference trace at this horizon because a closed base path of length 20 has absolute area at most 25.

Assume the signed controls are aligned to the defining frame. With inferred period q, the predicted endpoint in coordinate order $(x,y,w,z)$ after $X^aY^bX^{-a}Y^{-b}$ is $(0,0,0,ab\bmod q)$. The simulator separately executes each signed step. For each decoded period it checks all nonzero a and b from −5 through 5 except the unit pair $(1,1)$, which is checked separately. All **1,485 of 1,485** predicted endpoints agree. The largest complex difference between $\exp(2\pi i z/p)$ computed from the final residue and $\exp(2\pi i ab/q)$ is below $2.54\times10^{-15}$. This phase is calculated from the simulated endpoint. There is no independent phase detector.

## Exact ambiguity

On the entire plane $x=2$, interchange the commands Y and inverse Y, including both their y and z updates. The two signed neighbors are merely permuted at each affected site. The isotropic adjacency operator A is identical everywhere, so **every isotropic linear wave response** built from A alone is preserved, even with complete spatial readout and unlimited time. The script checks equality of both return traces through tick 20 for all 16 periods. Both controllers also give the same unit rectangle at the origin for every decoded period.

For $a=2$ the first vertical leg now moves by $-b$ and adds $-2b$ to z. The closing vertical leg at $x=0$ still moves by $-b$. The endpoint is
$$
(0,-2b,0,-2b\bmod p).
$$
For all other tested a the endpoint is unchanged. Hence **150 full endpoint predictions fail** under the alternate controller, ten per decoded period. The base fails to close even when the central phase happens to agree, which occurs if p divides $4b$. The reported failures count endpoints, not phase mismatches.

A single extra command test at $(a,b)=(2,1)$ with base closure readout separates these two controllers for every p. A finite set of such tests cannot certify arbitrary unvisited regions. The alternate controller violates the global frame assumption while preserving the underlying graph. An observer with reconstructed adjacency could specify a consistent geometric route, but would still need to register physical control labels to it.

Run python3 run.py here with the sibling returns directory present. The output is results.json. These are exact synthetic tests of a specified model. The command law and coordinate readout are additional assumptions beyond the passive echo.
