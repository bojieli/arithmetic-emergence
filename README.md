# Is the Universe a Computation?

**I simulated several universes with GPT-6.3 Astra and 32 GPUs.**

[Read the English article](experiments/manuscripts/04-x-article.md) · [阅读中文版](experiments/manuscripts/zh/article.md) · [English PDF](experiments/manuscripts/04-x-article.pdf) · [Technical papers](experiments/manuscripts/README.md) · [Experiment index](index/README.md)

Imagine two worlds that use different rules for multiplication. Observers in both measure the same limiting wave speed. What else could they measure to tell which world they live in?

In one model, the relative amplitudes of 125 oscillators at a single frequency identify the multiplication rule under specified symmetry assumptions. In another, three different rules predict exactly the same limiting speed. The difference lies in what each measurement preserves about the microscopic dynamics.

![Two networks distinguished by the distribution of detector readings](experiments/manuscripts/visuals/wide/detector.png)

## Reproduce a prediction on a CPU

Section 3 asks how accurately a discrete ring of oscillators can obey a conservation law. For one weak rotating mode on a uniform odd ring, the predicted exponent of fractional charge drift is N − 2 over a fixed observation time. Adding a second mode can change the exponent.

The following experiment needs Python 3, a POSIX shell and clang++ with C++17 support. It generates all its inputs locally. Run it from the repository root.

```sh
cd experiments/round1160/cycles
sh run.sh
cat score.log
```

The script builds the solver, runs 128 simulations and checks 48 exponents. For the single-mode nearest-neighbor cases, look for slopes near 3, 5, 7 and 9 in the p16 column. The ratio16 column shows how much the drift shrinks when the amplitude is halved. Compare the [prediction](experiments/round1160/cycles/protocol.md), [solver](experiments/round1160/cycles/cycle.cpp), [scoring code](experiments/round1160/cycles/score.py) and [report](experiments/round1160/cycles/report.md).

## Follow the experiments

| Question | Where to start |
|---|---|
| Can physical observations reveal arithmetic? | [Recovering the group](experiments/round616/audit/report.md) |
| What sets the accuracy of a conservation law? | [Spatial refinement](experiments/round1177/full/report.md) · [Exponent derivation](experiments/round1162/winding/report.md) |
| Why is there a speed limit? | [Wave propagation](experiments/round962/rotor/report.md) |
| Can an observer reconstruct time? | [Causal ordering](experiments/round515/causal/report.md) |
| What holds a wave together? | [Long runs](experiments/round660/assembled/report.md) · [Exact symmetry](experiments/round406/lift/report.md) |
| Why do different clocks agree? | [Grid refinement](experiments/round1820/finding.md) · [Reversal test](experiments/round1821/finding.md) · [Independent analysis](experiments/round1822/audit/finding.md) |
| Does the model bend light? | [Scalar geometry](experiments/round404/geometry/report.md) |
| Does memory require three dimensions? | [Memory tests](experiments/round1091/memory/report.md) |
| What selects worlds with observers? | [Observer selection](experiments/round1095/selection/report.md) |

The [index](index/README.md) covers 1,795 numbered directories. The original identifiers and relative locations are preserved because scripts and papers refer to earlier rounds. Start with the protocol, then read the report or finding. Some directories contain exploratory work or incomplete runs. The articles draw on several distinct models.

## Scope and dependencies

This repository contains source code, protocols, research notes, papers and article illustrations. Raw simulation data, machine logs, executable binaries and videos are omitted. Some historical analysis scripts expect locally generated outputs from other rounds. File names in reports identify those outputs. Numerical summaries in the papers and reports are retained.

Requirements vary by round. The research code includes Python, C++, CUDA and shell scripts. Some analyses use NumPy, SciPy or SymPy. Historical cluster launchers refer to machine aliases and paths from the original setup. Review their job counts, paths and commands before adapting them. Reading the articles and running the CPU example above require no cluster access.

See [article build instructions](experiments/manuscripts/README.md#build-the-articles) for the offline HTML editions.
