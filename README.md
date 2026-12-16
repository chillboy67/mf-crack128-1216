# mf-crack128-1216

[![make.fun · u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/chillboy67/mf-crack128-1216/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/chillboy67/mf-crack128-1216/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Crack 128 Big Numbers: Fastest Python Factorer.

`main.py` reads N then N integers (each at most 4611686018427387903) from
stdin and prints each number's prime factors in non-decreasing order.
Small factors are stripped with a single gcd against the product of all
primes up to 10000, primality is deterministic Miller-Rabin for this range,
and hard composites fall to Brent's Pollard rho, spread over all CPU cores
when there are many numbers.

Run: `python3 main.py < sample.txt`

Sample: 360 factors as `2 2 2 3 3 5`; 1000000016000000063 factors as
`1000000007 1000000009`.
