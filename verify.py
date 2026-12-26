#!/usr/bin/env python3
"""Finite exact checks for the split G2 affine holonomy theorem. Only the Python standard library is used."""
from fractions import Fraction as Q
from itertools import combinations, product

def check(ok, msg):
    if not ok:
        raise ValueError(msg)

def matrix(entries, n=7):
    a = [[0]*n for _ in range(n)]
    for (i,j), x in entries.items():
        a[i-1][j-1] = x
    return a

def transpose(a):
    return list(map(list,zip(*a)))

def mul(a,b):
    cols = transpose(b)
    return [[sum(c*d for c,d in zip(r,s)) for s in cols] for r in a]

def scale(c,a):
    return [[c*u for u in r] for r in a]

def add(a,b):
    return [[x+y for x,y in zip(r,s)] for r,s in zip(a,b)]

def bracket(a,b):
    return add(mul(a,b), scale(-1,mul(b,a)))

def flat(a):
    return [v for row in a for v in row]

def rank(rows):
    a = [list(map(Q,r)) for r in rows]
    i = 0
    for j in range(len(a[0])):
        k = next((k for k in range(i,len(a)) if a[k][j]),None)
        if k is None:
            continue
        a[i],a[k] = a[k],a[i]
        piv = a[i][j]
        a[i] = [u/piv for u in a[i]]
        for k in range(i+1,len(a)):
            v = a[k][j]
            if v:
                a[k] = [u-v*w for u,w in zip(a[k],a[i])]
        i += 1
    return i

def diag(vals):
    return [[v if i==j else 0 for j in range(len(vals))] for i,v in enumerate(vals)]

def g2():
    # The ordered weights are 2a+b, a+b, a, 0, -a, -a-b, -2a-b.
    w = [(2,1),(1,1),(1,0),(0,0),(-1,0),(-1,-1),(-2,-1)]
    A = matrix({(1,2):1,(3,4):1,(4,5):1,(6,7):1})
    B = matrix({(2,3):1,(5,6):1})
    a = matrix({(2,1):1,(4,3):2,(5,4):2,(7,6):1})
    b = transpose(B)
    O = matrix({})
    hp, hq = bracket(A,a),bracket(B,b)
    check(hp==diag([2*i-3*j for i,j in w]),'short coroot')
    check(hq==diag([-i+2*j for i,j in w]),'long coroot')
    for i,H in enumerate([hp,hq]):
        for j,(e,f) in enumerate([(A,a),(B,b)]):
            m = [[2,-3],[-1,2]][i][j]
            check(bracket(H,e)==scale(m,e) and bracket(H,f)==scale(-m,f),'Cartan action')
            check(bracket(e,[a,b][i])==([hp,hq][i] if i==j else O),'mixed brackets')
    for x,y in [(A,B),(a,b)]:
        check(bracket(y,bracket(y,x))==O,'long Serre relation')
        check(bracket(x,bracket(x,bracket(x,bracket(x,y))))==O,'short Serre relation')
    J = matrix({(i,8-i):(-1)**i for i in range(1,8)})
    for x in [A,B,a,b]:
        check(add(mul(transpose(x),J),mul(J,x))==O,'invariant form')
    C = bracket(A,B)
    D = bracket(A,C)
    E = bracket(A,D)
    F = bracket(B,E)
    pos = [A,B,C,D,E,F]
    check(rank([flat(m) for m in pos])==6,'positive root spaces')
    expected = {(0,1):C, (0,2):D, (0,3):E, (1,4):F, (2,3):scale(-1,F)}
    for i,j in combinations(range(6),2):
        check(bracket(pos[i],pos[j])==expected.get((i,j),O),'nilpotent brackets')
    check(C==matrix({(1,3):1,(2,4):-1,(4,6):1,(5,7):-1}),'C')
    check(D==matrix({(1,4):-2,(2,5):1,(3,6):1,(4,7):-2}),'D')
    check(E==matrix({(1,5):3,(3,7):-3}),'E')
    check(F==matrix({(1,6):-3,(2,7):-3}),'F')
    print('G2: Chevalley-Serre relations, invariant form and all 15 positive-root brackets OK')
    # All 21 cocycle equations on span(C,D,F). Coordinates are c,d,f.
    # [C,D]=-F, [C,F]=[D,F]=0.
    eq = []
    for blocks in [(scale(-1,D),C,diag([1]*7)),(scale(-1,F),O,C),(O,scale(-1,F),D)]:
        eq += [sum(row,[]) for row in zip(*blocks)]
    r = rank(eq)
    check(r==11,'cocycle rank')
    outside = diag([1]*21)[16:21]  # f_3 through f_7
    check(rank(eq+outside)==r, 'a possible central value outside im F')
    check(rank(eq+diag([1]*21)[14:21])==r+2,'lost a central coboundary')
    check(rank(F)==2,'central rank')
    # Map F onto its complete two-dimensional image, independently of the linear solve.
    check(F[0][5]==F[1][6]==-3,'central pivots')
    print(f'Heisenberg: rank {r} in 21 variables, possible central values = im F (dimension 2)')
    # On the two families in Lemma 4 the residues are separately affine
    # in x and y, and linear in (r,s,t). These evaluations determine them.
    def act(M, v):
        return [sum(c*d for c,d in zip(row,v)) for row in M]

    for x,y in product((0,1), repeat=2):
        for r,s,t in diag([1,1,1]):
            f = [0,0,r,s,t,0,0]
            def tail(Z):
                return [0]*5 + [-Q(v,3) for v in act(Z,f)[:2]]

            cases = [
                (add(C,scale(x,E)), add(D,scale(y,E)), -1,
                 [4*r+3*y*s+6*x*t, 7*s-3*y*t, 4*t]),
                (add(B,add(scale(x,C),scale(y,D))), E, 1,
                 [-6*r+3*x*s-6*y*t, -3*s-3*x*t, -6*t])]
            for X,Y,sign,target in cases:
                check(bracket(X,Y)==scale(sign,F), 'central sign')
                lhs = [3*(i-j-sign*k) for i,j,k in
                       zip(act(X,tail(Y)),act(Y,tail(X)),f)]
                check(lhs[2:5]==target, 'triangular identity')

    # Affine matrices in homogeneous coordinates. Products of length
    # at least two have zero rows 3,4,5, so the exponential on these
    # coordinates has no higher-order corrections.
    def lift(X, i, c):
        return [row+[c if j==i else 0] for j,row in enumerate(X,1)]+[[0]*8]
    lifts = [lift(D,5,-Q(2,3)),lift(E,4,1),lift(F,3,1)]
    increments = [{(5,8):-Q(2,3),(4,7):-2,(3,6):1},
                  {(4,8):1,(3,7):-3}, {(3,8):1}]
    for M,target in zip(lifts,increments):
        check(M[2:5]==matrix(target,8)[2:5], 'coordinate increments')
        for L in lifts:
            check(bracket(M,L)==matrix({},8), 'commuting lifts')
            check(mul(M,L)[2:5]==[[0]*8]*3, 'higher-order terms')
    print('Four-dimensional obstruction: both triangular identities OK')
    print('Sharp example: commuting affine lifts and coordinate increments OK')
    # A line in a split Cartan can kill at most one positive root.
    roots = [(1,0),(0,1),(1,1),(2,1),(3,1),(3,2)]
    for (x,y),(p,q) in combinations(roots,2):
        check(x*q!=y*p,'proportional positive roots')
    check(all(sum(x+y for x,y in s)>0 for k in range(1,7) for s in combinations(roots,k)),
          'zero sum of nonempty subset')
    print('G2: 15 pairs of root lines and 63 nonempty sums OK')

if __name__ == '__main__':
    g2()
    print('PASS. These finite computations do not verify the analytic or topological arguments.')
