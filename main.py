import sys
from math import gcd

# Sieve primes to 10000 and their product: one gcd per number strips every
# small prime factor at once (the product mod n is computed in C).
_N = 10000
_bs = bytearray(b"\x01") * (_N + 1)
_bs[0:2] = b"\x00\x00"
for _i in range(2, int(_N ** 0.5) + 1):
    if _bs[_i]:
        _bs[_i * _i :: _i] = b"\x00" * len(_bs[_i * _i :: _i])
PRIMES = [i for i in range(_N + 1) if _bs[i]]
PRIMORIAL = 1
for _p in PRIMES:
    PRIMORIAL *= _p

# Deterministic Miller-Rabin bases for n < 3.18e23 (covers n <= 2^62).
_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def is_prime(n):
    if n < 2:
        return False
    for p in _BASES:
        if n % p == 0:
            return n == p
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in _BASES:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _rho(n):
    """Brent's Pollard rho; returns a nontrivial factor of composite n."""
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        m = 256
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = m if m < r - k else r - k
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
            if g == n:
                c += 1
                continue
        return g


def _split(n, out):
    if n == 1:
        return
    if is_prime(n):
        out.append(n)
        return
    d = _rho(n)
    _split(d, out)
    _split(n // d, out)


def factorize(x):
    out = []
    g = gcd(x, PRIMORIAL)
    if g > 1:
        for p in PRIMES:
            if p * p > g:
                break
            if g % p == 0:
                while x % p == 0:
                    out.append(p)
                    x //= p
                g //= p
        if g > 1:  # g is prime (its square exceeds g after the loop)
            while x % g == 0:
                out.append(g)
                x //= g
    if x > 1:
        _split(x, out)
    out.sort()
    return out


def _work(x):
    return " ".join(map(str, factorize(x)))


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    xs = data[1 : 1 + n]
    lines = None
    # Many numbers at once: spread the rho work over every core. Fork start
    # keeps this cheap; any failure falls back to the serial path.
    if len(xs) >= 16:
        try:
            import os
            from multiprocessing import Pool

            workers = min(os.cpu_count() or 1, 8, len(xs))
            if workers > 1:
                with Pool(workers) as pool:
                    lines = pool.map(_work, xs, chunksize=1)
        except Exception:
            lines = None
    if lines is None:
        lines = [_work(x) for x in xs]
    sys.stdout.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
