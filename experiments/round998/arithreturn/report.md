# The arithmetic return misses the joint motion and age criteria

Scores (`latest.log`), [protocol](protocol.md). Signed .008 inputs, R36 axial, elapsed gain in microtime over 880–960. The positive final phase can exceed the isolated table. Only its last point uses the isolated terminal phase increment to extend the inverse when needed.

| Clock | x450 positive / negative | x960 positive / negative | Fitted speed ×10⁶ positive / negative | Age positive / negative | Even age | Odd age |
|---|---:|---:|---:|---:|---:|---:|
| W | 1.427 / −1.427 | −.014 / .015 | 40 / −41 | 5860 / 5274 | 5567 | 293 |
| M | 1.479 / −1.478 | −.055 / .064 | −87 / 106 | 59 / 12859 | 6459 | −6400 |
| P | 1.476 / −1.475 | −.075 / .089 | −114 / 148 | 5933 / 5997 | 5965 | −32 |

W meets both endpoint bounds but misses the outbound amplitude. M and P pass the outbound test but fail to return within the position and speed limits. The timing target is 10943 ±15% with spread below 10%. Both polarities fail. M's large directional term concerns adjacent-overlap phase. Projecting against launch instead gives +2198 microtime odd, as examined in R1045. No joint closed-path inference is justified.

The R1040 negative P motion forecast (`../../round1040/closure/cross.txt`) transferred from R1006 gives x450 −1.475043, x960 .089000 and speed +148.34×10⁻⁶. The observations are −1.475007, .089039 and +148.42×10⁻⁶. The more informative test of a changed return is R1041.
