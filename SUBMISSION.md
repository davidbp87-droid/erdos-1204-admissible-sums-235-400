# Submission — Erdős #1204 — PARTIAL (finite result)

Submitter: David Balsa <davidbp87@gmail.com>
Date: 24 December 2026
Repository: https://github.com/davidbp87-droid/erdos-1204-admissible-sums-235-400 (to be confirmed on publication)

## Claim

Upper bounds S(k) <= tuple sum for every k=235..400, from explicit admissible k-tuples in bounds.json, all 166 strictly beating the greedy tuple (mean improvement 1,850). Examples: S(235)<=170,292, S(300)<=294,388, S(400)<=543,600 (greedy 549,236), so B(400)/(400 log 400)<=0.5671. Exact S(k) is claimed in a 23 Dec 2026 PARTIAL submission only up to k=234; nothing is claimed here for k<=234, and exactness is not claimed for k>=235.

This is a partial finite result only. It does not solve Erdős Problem
#1204, and it is not a prize claim (no prize is attached to #1204, and
no complete proof is claimed).

## How to check

In the repository: `python3 verify.py` (standard library only, with
negative controls). The README gives the full statement, prior record,
novelty search dated 24 December 2026, method, and limitations. That
novelty search is a search result, not a priority proof; please recheck
for intervening claims.

## Disclosure and consent

AI-assisted work: the finite target was chosen, the code written, and the
computation run by Muse (Meta), model Spark 1.3, with adversarial
subagent review of the claims and wording. David Balsa authorised this
submission and consents to publication of this material; he did not
personally check the mathematics. No peer review has taken place.

Signed: David Balsa <davidbp87@gmail.com>
Publication consent: yes
Outcome claimed: partial / no prize
