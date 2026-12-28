"""Exact checks for the Gaussian width paper. Python 3 standard library."""
from fractions import Fraction as Q
from random import Random
from itertools import combinations

rng = Random(11503)

def mat(n, f):
    return [[Q(f(i,j)) for j in range(n)] for i in range(n)]

def tr(A):
    return list(zip(*A))

def mul(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in tr(B)] for row in A]

def inverse(A):
    n = len(A)
    U = [a+b for a,b in zip(A,mat(n,lambda i,j:i==j))]
    for k in range(n):
        pivot = U[k][k]  # positive for the positive definite input
        assert pivot>0
        U[k] = [v/pivot for v in U[k]]
        for i in range(n):
            if i!=k:
                U[i] = [v-U[i][k]*w for v,w in zip(U[i],U[k])]
    return [r[n:] for r in U]

def psd(A):
    # Exact symmetric elimination. A zero diagonal requires a zero row.
    for k,row in enumerate(A):
        if row[k]<0:
            return False
        if not row[k]:
            if any(row[k:]):
                return False
            continue
        for i in range(k+1,len(A)):
            for j in range(k+1,len(A)):
                A[i][j] -= A[i][k]*row[j]/row[k]
    return True

def gamma(x):
    return min(2*x*x,(x+1)**2)

def test(n,mixed):
    m = 2*n
    O = mat(m,lambda i,j:(j-i==n)-(i-j==n))
    S = mat(m,lambda i,j:i==j)
    for shift in (0,n,0):
        A = mat(n,lambda i,j:Q(rng.randint(-3,3),3))
        U = mat(m,lambda i,j:i==j)
        for i in range(n):
            for j in range(n):
                U[i+shift][j+n-shift] = A[i][j]+A[j][i]
        S = mul(U,S)
    assert mul(mul(S,O),tr(S))==O
    # S S^t is pure. An independent positive covariance gives a mixed seed.
    M = mul(S,tr(S))
    if mixed:
        H = mat(m,lambda i,j:Q(rng.randint(-2,2),5))
        L = mul(H,tr(H))
        M = mat(m,lambda i,j:M[i][j]+L[i][j]+Q(i==j,7))
    d = [Q(rng.choice([1,1,Q(7,5),2,Q(12,5),Q(5,2),5,101])) for _ in range(n)]
    G = [gamma(x) for x in d]
    c = max([Q(1)]+[(G[i]+G[j])/(d[i]+d[j])**2 for i,j in combinations(range(n),2)])
    assert 4-c>0 and (4-c)**2>=8
    R = mat(m,lambda i,j:M[i][j]+(i==j)*d[i%n])
    W = inverse(R)
    assert mul(W,R)==mat(m,lambda i,j:i==j)
    K = mat(n,lambda i,j:sum(W[a][b]**2 for a in (i,i+n) for b in (j,j+n))/2)
    for g in ([x/c for x in G], [min(G[i],d[i]**2+min(d)**2) for i in range(n)]):
        assert all(g[i]+g[j]<=(d[i]+d[j])**2 for i,j in combinations(range(n),2))
        assert psd(mat(n,lambda i,j:Q(i==j)/g[i]-K[i][j]))

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are active")
    for n in (1,2,3,4,5,8):
        for mixed in (False,True):
            for _ in range(10):
                test(n,mixed)
        print(n,"modes: 10 pure and 10 mixed seeds passed")
    # Negative control: vacuum homodyne with g=3 violates the one-mode test.
    assert not psd([[Q(1,3)-(Q(100,101)**2+Q(1,101)**2)/2]])
    # Rational pair with response weights G, near the sharp crossover.
    x,y = Q(1), Q(12,5)
    ratio = (gamma(x)+gamma(y))/(x+y)**2
    assert ratio==Q(338,289) and ratio>1
    print("Bell ratio at (1,12/5):",ratio)
    print("All 240 matrix checks and controls passed.")

