#!/usr/bin/env python3
"""Independent standard-library verifier for Erdős #1204 upper bounds.

For every k in 235..400, checks the exhibited tuple in bounds.json:
length k, strictly increasing, starts at 0, admissible (misses a residue
class modulo every prime p <= k; for p > k admissibility is automatic),
sum and diameter as recorded, sum <= recorded greedy sum. Recomputes the
greedy tuple sum independently for sample k. Negative controls included.
These are upper bounds on S(k)=k*B(k); exactness is NOT claimed.
"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))

def primes(n):
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * len(sieve[i * i :: i])
    return [i for i in range(n + 1) if sieve[i]]

def admissible(tup):
    k = len(tup)
    for p in primes(k):
        if len({a % p for a in tup}) == p:
            return False
    return True

def greedy_sum(k):
    pr = primes(k)
    used = [set() for _ in pr]
    total = 0
    taken = 0
    x = 0
    while taken < k:
        if all(len(used[j]) < pr[j] - 1 or x % pr[j] in used[j]
               for j in range(len(pr))):
            total += x
            taken += 1
            for j, p in enumerate(pr):
                used[j].add(x % p)
        x += 1
    return total

def main():
    data = json.load(open(os.path.join(HERE, "bounds.json")))
    assert [d["k"] for d in data] == list(range(235, 401)), "k range"
    beat = 0
    for d in data:
        tup = d["tuple"]
        assert len(tup) == d["k"] and tup[0] == 0
        assert all(tup[i] < tup[i + 1] for i in range(len(tup) - 1))
        assert sum(tup) == d["sum"], d["k"]
        assert tup[-1] - tup[0] == d["diameter"], d["k"]
        assert admissible(tup), d["k"]
        assert d["sum"] <= d["greedy_sum"], d["k"]
        if d["sum"] < d["greedy_sum"]:
            beat += 1
    for k in (235, 300, 400):
        d = data[k - 235]
        assert greedy_sum(k) == d["greedy_sum"], k
    # negative controls
    bad = data[0]["tuple"][:]
    bad[-1] += 1
    assert sum(bad) != data[0]["sum"]
    assert not admissible(list(range(235)))  # covers every residue mod small p
    d400 = data[-1]
    print(f"PASS #1204 upper bounds k=235..400: all tuples admissible; "
          f"{beat} of 166 strictly beat greedy; "
          f"S(400) <= {d400['sum']} (greedy {d400['greedy_sum']}), "
          f"B(400)/(400 log 400) <= {d400['sum']/400/(400*math.log(400)):.4f}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
