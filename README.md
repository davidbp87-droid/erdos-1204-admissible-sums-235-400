# Erdős #1204 — upper bounds for S(k)=k·B(k), 235 ≤ k ≤ 400

**Outcome: PARTIAL finite result.** Explicit admissible tuples giving upper
bounds only. This does not solve Erdős Problem #1204, proves no asymptotic
and no exact value, and is not a prize claim (no prize is attached to #1204).

## Problem

A set of integers is *admissible* if it misses a residue class modulo every
prime. For admissible $0 \le a_1 < \dots < a_k$, let $A(k)$ be the minimal
diameter $a_k$, $B(k)$ the minimal mean, and $S(k) = kB(k)$ the minimal sum.
Is $A(k) \sim k\log k$ and $B(k) \sim \tfrac12 k\log k$? Known:
$(\tfrac12+o(1))k\log k \le A(k) \le (1+o(1))k\log k$; the asymptotics are open.

## Result

For **every $k$ with $235 \le k \le 400$**, `bounds.json` contains an
explicit admissible $k$-tuple starting at 0, hence an upper bound
$S(k) \le \text{(tuple sum)}$. **All 166 tuples strictly beat the greedy
tuple** (mean improvement 4,351; maximum 7,030, after the deletion pass
of 2026-12-25 described below). Sample:

| k | S(k) ≤ | greedy sum | diameter | B(k)/(k log k) ≤ |
|---:|---:|---:|---:|---:|
| 235 | 170,292 | 172,876 | 1,590 | 0.5648 |
| 250 | 195,384 | 198,116 | 1,716 | 0.5662 |
| 300 | 291,138 | 294,746 | 2,072 | 0.5671 |
| 350 | 404,656 | 411,100 | 2,468 | 0.5639 |
| 400 | 543,600 | 549,236 | 2,918 | 0.5671 |

Exactness/minimality is **not** claimed for any of these bounds.

## Prior record and novelty check (24 December 2026)

- Exact $S(k)$ for $k \le 147$ was reported on the Erdős problems forum
  (greedy is sum-optimal iff $k \le 92$; $S(93)=22{,}474$ vs greedy 22,480).
- A submission reviewed 23 December 2026 (verdict PARTIAL) claims exact
  $S(k)$ for all $k \le 234$; reviewers verified all witness tuples and
  reran the exhaustive lower-bound search for ten values of $k$ up to 122.
  We therefore claim nothing new for $k \le 234$ and start at $k=235$.
- OEIS A008407 ($A(k)$) b-file ends at $a(342)=2328$ (diameter, not sum).
- December 2026 Zenodo notes on #1204 are asymptotic. Searches of
  erdosproblems.com, erdosproblemaday submissions, OEIS (including
  b-files) and Zenodo/DataCite on 24 December 2026 found no published
  $S(k)$ bounds for $k \ge 235$. That is a search result, not a priority
  proof; recheck before relying on novelty.

## Method

Missed-residue formulation: choose a missed residue $r_p$ for each prime
$p \le k$ and take the $k$ smallest survivors
$\{x \ge 0 : x \not\equiv r_p \pmod p \ \forall p\}$; an optimal tuple has
this form. Simulated annealing over the vector $(r_p)$ starting from the
greedy tuple's missed residues, then coordinate-descent polish
(`anneal.py`, numpy; seeds and iteration counts in the code/logs). A
second, longer pass (`pass2.log`) improved every $k$ whose first-pass
improvement over greedy was under 300. Positive control: the annealer
recovers the known exact optimum $S(93)=22{,}474$.

Deletion pass (2026-12-25, reviewer suggestion; `deletion_pass.py`): a
subset of an admissible tuple is admissible, so for each $k$ the
$k$ smallest elements of any annealed $K$-tuple with $K\ge k$ give a
candidate bound. Taking the minimum over all $K$ lowered **156 of the
166 bounds** (total lowering 415,222; mean 2,501 per bound). Each row
of `bounds.json` records `deletion_source_k`, the $K$ its tuple came
from. `verify.py` was rerun after the pass and passes (all 166 tuples
admissible, all strictly beating greedy).

## Verification

`python3 verify.py` — standard library only: checks every tuple's length,
order, sum, diameter and admissibility directly, recomputes greedy sums
independently for sample $k$, and runs negative controls.

## Limitations

Upper bounds only; the true $S(k)$ may be substantially smaller. No
asymptotic claim, no peer review. AI-assisted; see SUBMISSION.md.
