# z3 sweep of OPEN / CONDITIONAL conjectures (Cazenave archive, arXiv:2611.03879)

STATUS: PARTIAL. The conditional rows were 3364 of 3798 done when this README was written. The open-row pass
(`scripts/run_open.sh`, detached, log `logs/p2_open_sqen.log`, output `results/p2_open_sqen.jsonl`) starts by
itself when the conditional pass ends. To refresh proved.csv, run:
`python3 -I scripts/assemble.py . <index_conjectures.csv>`, then `python3 -I scripts/numcheck.py graphs8.pkl <index> proved.csv`.

## Files
- `scripts/lemlib.py`: all lemma encodings. Each one is written once and evaluated both as a z3 constraint and numerically.
- `scripts/prover.py`: parser and encoder, re-implemented from the archive's lang.py and prove.py, which were read as text only.
- `scripts/sweep.py`: resumable driver. A worker is killed if it runs past its time limit. Every proof is re-confirmed with its unsat core alone, followed by a vacuity check.
- `scripts/assemble.py` builds `proved.csv` and `doubtful.csv`. `scripts/numcheck.py` runs soundness check (a). `scripts/check_lemmas.py` runs checks (b) and (c). `scripts/semantics_check.py` compares the evaluator with the archive's `marge_base` column.
- `graphs8.pkl` is our own invariant database: all 12,112 connected graphs on 2 to 8 vertices from `nauty-geng -c`.

## Lemma encodings used (D = max degree, d = min degree, mu1 >= mu2 = the two LARGEST Laplacian eigenvalues)
Tier csv (lemmes.csv, statut théorème): n>=2; 1<=d<=D<=n-1; 2<=rA<=n; rad,dia>=1; m>=1; R>0; 0<=mu2<=mu1; l2<=l1;
n-1<=m<=n(n-1)/2; nd<=2m<=nD; rad<=dia<=2rad; dia<=n-1; 2rad<=n; D<=n-dia+1; complete_char; rad1_char;
rA>=dia and (dia>=3 -> rA>=4); 2m<=rA l1^2; l1^2+l2^2<=2m; mu1+mu2<=2m and (n-1)mu1>=2m; m<=R D and R d<=m;
2m<=n l1 and l1<=D; l1^2>=D and l1>=1; l1^2<=2m-n+1; l2<l1; l2_sign; 2 l2<=n-2; mu1_deg (D+1<=mu1<=min(n,2D), (n-1)mu1>=nD);
mu2_deg ((n=2, mu2=0) or (n>=3, mu2>=max(1,d))); R^2>=n-1 and 2R<=n; yang_lu R>=dia/2+sqrt2-1; mined_1 mu2>=l2+1;
mined_5 rad<=rA/2+1; mined_9 R>=2l2/3+sqrt2; mined_15 R>=l1/2+1/2.
Tier new (proved after the archive): 4R>=1+sqrt(8m+1); mined_17 2R^2>=m+1; mined_4 R>=2sqrt(m)/3+1/3;
mined_2 R>=1.5sqrt(rA)+1-1.5sqrt2; 2R<=rA l1; 2R^2<=rA m; l1<=R+mu2; mu2+rA<=2m; mined_12 mu2^2>=4l2+1;
mined_13 mu1^2>=4l2+8; mu1<=l1^2+1; mined_16 sqrt(mu1)<=l1+sqrt2-1; mined_8 sqrt(mu1)<=l1^2/4+5/4; mined_6 3R^2<=m^2+2;
mined_19 3l2<=m-1.
Tier sqen ("conditional on arXiv:2607.18031"): l2>=0 -> l1^2+l2^2<=2m-n+1; 2m>=l1^2+(l2+1)^2; m>=l1(l2+1); R>=l2+1.
Not used: randic_rad, mined_0, mined_3, mined_10, mined_20, any llm_*, fms, haemers, anderson_morley, berman_zhang.
A sqrt is encoded exactly with a fresh s, s>=0, s^2=x. Integrality is used only in the second attempt, where n, m, rA, rad, dia, D, d and the degree witnesses are z3 Ints.

## Formula semantics
rank(L) = n-1; tr(A) = 0; tr(L) = 2m; temp(v) = deg/(n-deg); weight(u,v) = 1/sqrt(deg u deg v).
max_v: the maximum equals f(x) for some witness x in [d,D], and it is >= f(D) and >= f(d).
max over edges: the maximum equals f(x,y) for witnesses x, y in [d,D], and it is >= f(D,z) and >= f(z,D).
A proof also certifies definedness: every sqrt argument is >= 0, every denominator is != 0, every log argument is > 0, and every real-power base is > 0.
log and non-integer or variable powers: these use the archive's axioms, each of them true.
- log: 1-1/t <= log t <= t-1; log t <= 0.3679 t; the sign of log t matches t-1; Pade bounds on each side of 1; log is monotone; log sqrt x = (log x)/2.
- power: log p = b log a; p >= T3(log p); Bernoulli bounds.
- Constant subterms also get bounds from mpmath interval arithmetic (200 bits), converted EXACTLY to rationals.
An early bug in this conversion (rounding the endpoints to doubles made sqrt(2) contradictory) was caught by spurious empty-core proofs and fixed before every run that counts.
