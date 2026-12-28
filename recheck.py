"""Audit of both proofs. Python 3, no dependencies. All arithmetic exact."""
from fractions import Fraction as F
from random import Random
from itertools import combinations
from collections import Counter

rng = Random(50113)
counts = Counter()

def transpose(A):
    return list(zip(*A))

def product(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in transpose(B)] for row in A]

def matrix(n,f):
    return [[f(i,j) for j in range(n)] for i in range(n)]

def tsquare(A):
    return sum(x*y for r,c in zip(A,transpose(A)) for x,y in zip(r,c))

def gram_norms(Z,X):
    # Z columns are pairs of real and imaginary integer vectors.
    a,b = map(list,zip(*Z))
    def form(U,V):
        return product(product(U,X),transpose(V))
    aa,ab,ba,bb = form(a,a),form(a,b),form(b,a),form(b,b)
    def sq(i,j,s):
        return (aa[i][j]+s*bb[i][j])**2+(s*ab[i][j]-ba[i][j])**2
    return matrix(len(Z),lambda i,j:sq(i,j,1)),matrix(len(Z),lambda i,j:sq(i,j,-1))

def test(n,mixed,trial):
    m = 2*n
    I = matrix(m,lambda i,j:int(i==j))
    J = matrix(m,lambda i,j:int(j-i==n)-int(i-j==n))
    S = I
    for p in (0,n,0):
        U = matrix(m,lambda i,j:int(i==j))
        for i in range(n):
            for j in range(i+1):
                U[p+i][n-p+j] = U[p+j][n-p+i] = rng.randrange(-2,3)
        S = product(U,S)
    assert product(product(S,J),transpose(S)) == J
    s = transpose(S)
    B = [(s[i],[-x for x in s[i+n]]) for i in range(n)]
    if mixed:
        B.extend((row,[0]*m) for row in I)
    M = product(S,transpose(S))
    M = matrix(m,lambda i,j:M[i][j]+mixed*I[i][j])
    Z = [(I[i],I[n+i]) for i in range(n)]+B
    w = [F(rng.choice((1,2,F(12,5),F(5,2),5,101))) for _ in range(n)]
    if trial==0:
        w = [F(1)]*n
    if n>=3 and trial==1:
        w[:3] = [F(1),F(12,5),F(101)]
    G = [min(2*v*v,(v+1)**2) for v in w]
    c = max([F(1)]+[(G[i]+G[j])/(w[i]+w[j])**2 for i,j in combinations(range(n),2)])
    g = [v/c for v in G]
    if trial%3==2:
        g = [min(x,v*v+1) for x,v in zip(g,w)]
    counts["c>1"] += int(c>1)
    A = matrix(m,lambda i,j:rng.randrange(-4,5))
    X = matrix(m,lambda i,j:A[i][j]+A[j][i])
    if trial==0:
        X = matrix(m,lambda i,j:I[i][j]*(1 if i<n else -1))
    R = matrix(m,lambda i,j:M[i][j]+I[i][j]*w[i%n])
    target = 2*tsquare(product(R,X))
    lower = sum(g[i]*(X[i][i]+X[i+n][i+n])**2 for i in range(n))
    # Original complex factorization
    d = w+[F(1)]*len(B)
    h = g+[F(0)]*len(B)
    b = [max(-1,u-v*v) for u,v in zip(h,d)]
    counts["floor used"] += int(any(u-v*v < -1 for u,v in zip(g,w)))
    Y,T = gram_norms(Z,X)
    assert list(map(sum,Y)) == list(map(sum,T))
    total = slack = 0
    for i,di in enumerate(d):
        for j,dj in enumerate(d):
            a = di*dj
            t = F(b[i]+b[j],2)
            assert a-t>=0 and a+t>=0
            total += a*(Y[i][j]+T[i][j])
            slack += (a-t)*T[i][j]+(a+t-(h[i] if i==j else 0))*Y[i][j]
    assert target==total and slack==target-lower>=0
    # Second proof, direct real 2-by-2 blocks
    XM = product(X,M)
    H = product(XM,X)
    r = [sum(X[i][j]*X[i+n][j+n]-X[i][j+n]*X[i+n][j] for j in range(n)) for i in range(n)]
    p = [H[i][i]+H[i+n][i+n] for i in range(n)]
    assert all(t>=2*abs(q) for t,q in zip(p,r))
    assert tsquare(XM)>=2*sum(r)
    slack2 = 2*(tsquare(XM)-2*sum(r))
    for i in range(n):
        extra = 4*(w[i]*p[i]-(b[i]-1)*r[i])
        assert extra>=0
        slack2 += extra
        for j in range(n):
            x,y,z,t = X[i][j],X[i][j+n],X[i+n][j],X[i+n][j+n]
            term = 2*w[i]*w[j]*(x*x+y*y+z*z+t*t)+2*(b[i]+b[j])*(x*t-y*z)
            if i==j:
                term -= g[i]*(x+t)**2
            assert term>=0
            slack2 += term
    assert slack2==target-lower
    if c>1 and any(map(any,X)):
        assert slack2>0
    counts["tests"] += 1

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for n in (1,2,3,4,8):
        for mixed in (0,1):
            for trial in range(12):
                test(n,mixed,trial)
    print(dict(counts))
    print("Both exact slack decompositions agree with direct trace evaluation.")
