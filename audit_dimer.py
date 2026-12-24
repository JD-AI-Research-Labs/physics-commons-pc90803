"""Local two-site checks for PC-90803 using exact arithmetic."""
from fractions import Fraction as F

if not __debug__:
    raise SystemExit("Run with Python assertions enabled")
from collections import defaultdict
from itertools import product
from math import isqrt
from functools import cmp_to_key
# Each local vector represented as signed list of (conduction occupancy,local spin), normalized by sqrt(length).
states=(
 ((1,1,+1),(2,0,-1)),
 ((1,1,+1),(2,0,+1)),
 ((1,0,+1),),((2,1,+1),),
 ((0,0,+1),),((0,1,+1),),((3,0,+1),),((3,1,+1),)
)
# Local occupations: bit 0 up, bit 1 down. Localized spins 0 up, 1 down.
lab='oTTTCCCC'
pairs=list(product(range(8),repeat=2))
basis=[[(x+(y<<2),a,b,m*n) for x,a,m in states[i] for y,b,n in states[j]] for i,j in pairs]
def hop(source):
    result=defaultdict(int)
    for mask,a,b,s in source:
        for i in range(4):
            j=i^2
            if (mask>>i)&1 and not (mask>>j)&1:
                result[mask^(1<<i)^(1<<j),a,b] -= s*(-1)**((mask>>(min(i,j)+1))&1)
    return result
def mag(source):
    return {(k,a,b):s*(b-a) for k,a,b,s in source}
def mat(op,src):
    h=op(src)
    return [sum(c*h.get((k,a,b),0) for k,a,b,c in out) for out in basis]
V=[mat(hop,b) for b in basis]
M=[mat(mag,b) for b in basis]
def norm(j):
    return len(basis[j])
def col(j):
    return tuple(lab[i] for i in pairs[j])
def wt(j,forced):
    p=col(j)
    w=F(1,3)**p.count('T')
    if forced is not None: w*=F(4,3)**(p.count('o')-len(forced))
    return w
def weighted(j,forced):
    rat=irr=F(0)
    for i,elem in enumerate(V[j]):
        if not elem or any(col(i)[k]!='o' for k in forced): continue
        nt=col(i).count('C')-col(j).count('C')
        assert nt%2==0
        den=norm(i)*norm(j)
        num=abs(elem)*wt(i,forced)/wt(j,None)*F(2,7)**(nt//2)
        if den in (1,4,16): rat+=num/isqrt(den)
        else:
            assert den in (2,8)
            irr+=num/isqrt(2*den)
    return rat,irr
def compare(x,y):
    # Sign of a + b*sqrt(2) by rational arithmetic.
    a,b=x[0]-y[0],x[1]-y[1]
    if b<0: return -compare(y,x)
    if a>=0: return int(a>0 or b>0)
    return 1 if 2*b*b>a*a else -1
whole={'oo': (F(4,7),0), 'To':(F(12,7),0), 'Co':(F(5,6),F(1,6)),
       'TT':(F(36,7),0), 'CT':(0,F(5,2)), 'CC':(F(21,4),0)}
single={'Co':(F(1,2),0), 'CT':(0,F(3,2)), 'CC':(F(35,12),0)}
double={'CC':(F(7,4),0)}
for forced in [(),(0,),(1,),(0,1)]:
    bounds=defaultdict(set)
    for j in range(64):
        key=''.join(sorted(col(j)))
        bounds[key].add(weighted(j,forced))
    print(forced)
    for key,p in sorted(bounds.items()):
        rat,irr=max(p,key=cmp_to_key(compare))
        assert (rat,irr)==(whole,single,double)[len(forced)].get(key,(0,0))
        print(key, rat, '+',irr,'sqrt2')
# Use unnormalized basis for exact coefficients v_j so psi=sum_j v_j b_j.
def act(op,v):
    return [sum(F(op[j][i],norm(i))*v[j] for j in range(64)) for i in range(64)]
def inner(v,w):
    return sum(norm(j)*v[j]*w[j] for j in range(64))
def inv(v,x):
    return [a/(b-x) if b!=x else F(0) for a,b in zip(v,E)]
def comb(a,v,b,w): return [a*u+b*t for u,t in zip(v,w)]
E=[F(3,4)*col(i).count('C')+col(i).count('T') for i in range(64)]
g=[F(1,2)]+[F(0)]*63
g1=inv(act(V,g),0)
g1=[-a for a in g1]
g2=comb(-1,inv(act(V,g1),0),-inner(g1,g1)/2,g)
m,m1,m2=[act(M,t) for t in (g,g1,g2)]
b1=comb(1,m1,1,inv(act(V,m),1))
total=3*(2*inner(m,m2)+inner(m1,m1))/2
h2=inner(act(V,g),inv(act(V,g),0))-inner(act(V,m),inv(act(V,m),1))/inner(m,m)
print(total,total/3-inner(b1,b1)/2,h2)
assert (total,total/3-inner(b1,b1)/2,h2)==(F(5,6),-F(11,18),-F(10,3))
