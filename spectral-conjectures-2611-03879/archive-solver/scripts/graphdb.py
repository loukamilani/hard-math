"""Own graph database: invariants of every connected graph on 2..NMAX vertices (nauty-geng -c).
Written independently of the archive code. Output: pickle with a list of per-n dicts of numpy arrays.
mu1 >= mu2 are the two LARGEST Laplacian eigenvalues; l1 >= l2 the two largest adjacency eigenvalues.
"""
import pickle
import subprocess
import sys
import numpy as np


def decode_g6(line):
    s = line.strip()
    n = s[0] - 63
    bits = []
    for c in s[1:]:
        v = c - 63
        for k in range(5, -1, -1):
            bits.append((v >> k) & 1)
    A = np.zeros((n, n), dtype=np.int64)
    p = 0
    for j in range(1, n):
        for i in range(j):
            if bits[p]:
                A[i, j] = A[j, i] = 1
            p += 1
    return A


def ecc_all(A):
    n = len(A)
    D = np.full((n, n), -1)
    for s in range(n):
        D[s, s] = 0
        fr = [s]
        k = 0
        while fr:
            k += 1
            nf = []
            for u in fr:
                for v in np.nonzero(A[u])[0]:
                    if D[s, v] < 0:
                        D[s, v] = k
                        nf.append(v)
            fr = nf
    assert (D >= 0).all()
    return D.max(axis=1)


def build(nmax):
    out = []
    for n in range(2, nmax + 1):
        lines = subprocess.run(['nauty-geng', '-cq', str(n)], capture_output=True, check=True).stdout.split(b'\n')
        lines = [l for l in lines if l]
        recs = {k: [] for k in ['n', 'm', 'rA', 'l1', 'l2', 'mu1', 'mu2', 'R', 'rad', 'dia', 'D', 'd']}
        degs, edges = [], []
        for l in lines:
            A = decode_g6(l)
            deg = A.sum(1)
            L = np.diag(deg) - A
            ea = np.linalg.eigvalsh(A.astype(float))
            el = np.linalg.eigvalsh(L.astype(float))
            ev = np.linalg.eigvalsh(A.astype(float))
            rA = int((np.abs(ev) > 1e-8).sum())
            e = ecc_all(A)
            I, J = np.nonzero(A)          # ordered pairs (both directions)
            R = float((1 / np.sqrt(deg[I] * deg[J])).sum() / 2)
            for k, v in [('n', n), ('m', A.sum() // 2), ('rA', rA), ('l1', ea[-1]), ('l2', ea[-2]),
                         ('mu1', el[-1]), ('mu2', el[-2]), ('R', R), ('rad', e.min()), ('dia', e.max()),
                         ('D', deg.max()), ('d', deg.min())]:
                recs[k].append(float(v))
            degs.append(deg.astype(float))
            edges.append(np.stack([deg[I], deg[J]], 1).astype(float))   # (u-degree, v-degree)
        d = {k: np.array(v) for k, v in recs.items()}
        d['deg'] = degs
        d['edges'] = edges
        out.append(d)
        print(n, len(lines), file=sys.stderr)
    return out


if __name__ == '__main__':
    db = build(int(sys.argv[1]))
    pickle.dump(db, open(sys.argv[2], 'wb'))
