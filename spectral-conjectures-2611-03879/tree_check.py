import sys, math, subprocess, numpy as np, networkx as nx
for n in range(2, int(sys.argv[1]) + 1):
    p = subprocess.Popen(["nauty-gentreeg", "-q", str(n)], stdout=subprocess.PIPE)
    best = -1; c = 0; ok5 = True
    for line in p.stdout:
        G = nx.from_sparse6_bytes(line.strip()); A = nx.to_numpy_array(G, nodelist=range(n))
        mu = np.linalg.eigvalsh(np.diag(A.sum(axis=1)) - A); v = mu[-2]
        rk = int((np.abs(np.linalg.eigvalsh(A)) > 1e-8).sum())
        if v + rk > 2 * (n - 1) + 1e-9: ok5 = False
        best = max(best, v); c += 1
    print(f"trees n={n:2d} ({c:7d}): max mu_2 = {best:.6f}  ceil(n/2) = {math.ceil(n/2)}  mu_2<=ceil(n/2): {best <= math.ceil(n/2) + 1e-9}  Conj5 holds: {ok5}", flush=True)
