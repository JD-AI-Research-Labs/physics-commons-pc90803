"""Diagnostic quadrature checks of N1 and the finite-grid convention."""
from math import *
import numpy as np

if not __debug__:
    raise SystemExit("Run with Python assertions enabled")
from scipy.special import ellipkm1
from scipy.integrate import quad

def peak(logj):
    # v=log(4/E). Integrate the product-density formula.
    def density(v):
        return ellipkm1(exp(-2*v))/pi**2
    a=quad(lambda v:density(v)/(1-.75*exp(v-logj)),0,logj,epsabs=1e-10)[0]
    b=quad(lambda v:4*density(v)*exp(logj-v),logj,logj+50,epsabs=1e-10)[0]
    return (a+b)/4
for l in (5,10,20,40):
    coeff=(peak(3*l)-2*peak(2*l)+peak(l))/(2*l*l)
    print(l,coeff,1/(8*pi*pi))
for L in (8,16,24,32,64):
    x,y=np.indices((L,L))
    E=-2*(np.cos(2*pi*x/L)+np.cos(2*pi*y/L))
    E[((x+y)%L==L//2)|((x-y)%L==L//2)]=0
    assert np.sum(E==0)==2*L-2
    for J in (.02,.1):
        a=np.maximum(J,abs(E)-3*J)
        def chi(i,j):
            e1=np.roll(E,(i,j),axis=(0,1))
            a1=np.roll(a,(i,j),axis=(0,1))
            return np.mean(((E>=0)&(e1<0))/(a+a1))
        z=chi(L//2,L//2)
        assert abs(z+(2*L-2)/(4*L*L*J)-np.mean(1/a)/4)<1e-12
        h=max(chi(i,j) for i in range(L) for j in range(L))
        print(L,J,z,h,h-z)
        assert h<=z+(2*L-2)/(4*L*L*J)+1e-12
