"""Small algebra diagnostic for (W5), independent of lattice dimension and dispersion."""
from functools import reduce
from itertools import product
import numpy as np

if not __debug__:
    raise SystemExit("Run with Python assertions enabled")

N = 4         # cyclic Fourier transform with non-real entries
D = 1 << N    # local moments
sigma = np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
S = np.array([[reduce(np.kron, [s/2 if x == y else np.eye(2) for y in range(N)])
               for s in sigma] for x in range(N)])
S_hat = np.fft.fft(S, axis=0)/N
A = np.array([[np.einsum('i,ijk->jk',sigma[:,p%2,q%2],S_hat[(p//2-q//2)%N])/2
               for q in range(2*N)] for p in range(2*N)])

def mul(x,y):
    return np.einsum('ij,jk->ik',x,y)

def comm(x,y):
    return mul(x.conj().T,y) - mul(y,x.conj().T)

def operator(matrix):
    return matrix.transpose(0,2,1,3).reshape((2*N*D,)*2)

C1 = -A.swapaxes(0,1)/N
C2 = A/N
residuals = []
for k,r,q in product(range(N),range(2*N),range(2*N)):
    p = (2*k,2*k+1)
    first = sum(comm(A[i,q],A[i,r]) for i in p)
    second = sum(comm(A[q,i],A[r,i]) for i in p)
    residuals.extend([np.max(abs(first-C1[r,q])),np.max(abs(second-C2[r,q]))])
print("Commutator maximum entry residual",max(residuals))
assert max(residuals) < 1e-13
for C in (C1,C2):
    vals = np.linalg.eigvalsh(operator(C))
    print("Commutator endpoints", vals[0], vals[-1])
    assert abs(vals[0]+3/(4*N)) < 1e-13 and abs(vals[-1]-1/(4*N)) < 1e-13

# Full electron Fock space, no particle-hole relabelling in the implementation.
# c and cd apply annihilation/creation operators directly by parity of the bit string.
F = 1 << (2*N)
rng = np.random.default_rng(20261224)
psi = rng.standard_normal((D,F)) + 1j*rng.standard_normal((D,F))
psi[:,[i.bit_count()!=N for i in range(F)]] = 0
psi /= np.linalg.norm(psi)
c = np.zeros((2*N,D,F),complex)
cd = np.zeros_like(c)
for i,t in product(range(2*N),range(F)):
    bit = 1 << i
    out = c if t & bit else cd
    out[i,:,t ^ bit] = (-1)**((t & (bit-1)).bit_count()) * psi[:,t]

def sq(v):
    return np.vdot(v,v).real

# Split labels by orbital, use arbitrary positive weights to probe both denominators.
J = .1
a = J*np.repeat([1.,4.,1.,6.],2)
P, M = range(4), range(4,8)
B = T = R = K = excess = paired = squares = 0.
for X,Y,v,w,wd,C,sign in ((P,M,c,cd,c,C1,1),(M,P,cd,c,cd,C2,-1)):
    for i in X:
        blocks = {j:(A[i,j] if sign==1 else A[j,i])/(a[i]+a[j]) for j in Y}
        z = sum(mul(blocks[j],wd[j]) for j in Y)
        B += a[i]*sq(z)
        T += a[i]*sum(sq(mul(blocks[j],psi)) for j in Y)
        R += a[i]*sq(sum(mul(blocks[j].conj().T,w[j]) for j in Y))
        if i%2 == 0:  # C has already summed the external spin
            K += a[i]*sum(np.vdot(w[r],mul(C[r,j],w[j])).real/((a[i]+a[j])*(a[i]+a[r]))
                      for j,r in product(Y,Y))
        excess += a[i]*sq(v[i])
        squares += a[i]*sq(v[i]+sign*J*z)
paired = 2*J*sum(np.vdot(c[p],mul(A[p,q],c[q])).real for p,q in product(P,M))
mu = np.array([sum(sq(mul(s,psi)) for s in sk) for sk in S_hat])
fourier = sum(mu[(p//2-q//2)%N]/(2*(a[p]+a[q])) for p,q in product(P[::2],M[::2]))
errors = [abs(B-T+R+K),abs(T-fourier),abs(paired+excess+J*J*B-squares)]
print("Normal-order, Fourier and square residuals", *errors)
assert max(errors) < 1e-12
assert abs(K) <= 3*(sum(sq(c[p]) for p in P)+sum(sq(cd[q]) for q in M))/(16*J)
