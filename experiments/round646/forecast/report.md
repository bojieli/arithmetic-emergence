# Fresh launch forecasts

The R641 forecast (`../../round641/native/forecast.txt`) predicted all four new random launches within 0.81% for the first 1% E100 crossing. At seed 646 the odd-only disturbance crossed at 1027000 and the even-only one at 1197000, within 0.64% and 0.23% of the respective forecasts.

The full-seed jobs were already running when the prediction file was saved. The file modification time was 17:13:55, before I queried endpoint energies at 17:14 and before the first-crossing evaluation. I saw seed 646's late energy before receiving the prediction message. Both parity jobs started after forecast receipt. The [second batch](../../round647/forecast/report.md) uses a hash check before launch.

Results (`comparison.log`) · [Scoring](evaluate.py)
