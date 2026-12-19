# Late weak loss

Using the [specified reference](protocol.md), the seeded and unseeded .05 traces at 100M retain .83414 and .84837 in E100 on the final 20 records. Their first 20-record means below 99% end at 40.975M and 51.210M. The 90% times are 51.170M and 62.255M. Halving dt moves the seeded crossings to 39.650M and 50.205M. Shared R634 samples agree exactly where available. R662 uses its own reference and single-sample primary endpoint. These finite-duration losses preclude an unchanging plateau on this timescale. Results (`results.log`).
