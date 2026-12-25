# Follow-up Erdős #1204

Correction / follow-up (2026-12-25, review): a deletion pass was added. A subset of an admissible tuple is admissible, so for each k the k smallest elements of any annealed K-tuple (K>=k, 235<=K<=400) give a candidate upper bound for S(k). Taking the minimum lowered 156 of the 166 bounds in bounds.json (total lowering 415,222; e.g. S(250)<=195,384, S(300)<=291,138, S(350)<=404,656; S(235) and S(400) unchanged). Each row records deletion_source_k. verify.py rerun after the pass: PASS, all 166 tuples admissible and strictly beating greedy. See deletion_pass.py and the updated README table.

Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes.
AI disclosure: produced by Muse (Meta), model Muse Spark 1.3; David authorised the work and publication but has not personally checked the mathematics. Not human peer reviewed.
