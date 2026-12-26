"""Bound the signed Gaussian integral for a growing message (mpmath 1.3.0)."""
from mpmath import iv
iv.dps = 32
one = iv.mpf(1)
half = one / 2

def check(test, msg):
    if not test:
        raise AssertionError(msg)

def cap(y):
    return 2 / (2 + iv.exp(y) + iv.exp(-y))

def phi(x):
    return iv.exp(-x*x/2) / iv.sqrt(2*iv.pi)

def simp(fun, a, b, segments=512):
    # Smooth pieces have modulus <= 2 in the complex radius-1/2 discs.
    # Cauchy gives |f''''| <= 768. Split the cap at 1.
    width = (b-a)/segments
    s = fun(a)+fun(b)
    for j in range(1,segments):
        s += (4 if j%2 else 2)*fun(a+width*j)
    return width*s/3 + iv.mpf([-1,1])*(b-a)*width**4*768/180

scale = 4*iv.log(2)/iv.pi
def U(v):
    D = (2+v)/(1+v)
    return cap(scale*iv.sqrt(4*D/((1+v)*(D*D-1))))

C = scale*iv.sqrt(8*one/3)
alpha, beta = 3*one/10, one/5
rt = iv.sqrt(2*one)
def tail(a):
    return half-simp(phi,0*one,a)

def cost(u):
    first = phi(u-half)-phi(u+half)
    fair = phi(u-one)-phi(u+one)
    paired = rt*(phi(rt*(u-one))-phi(rt*(u+one)))
    factor = cap(C*(u if u<=one else one))
    return factor*(first-alpha*fair-beta*paired)

base = tail(half)+alpha*(U(one)-tail(one))+beta*(U(half)-tail(rt))
print("Benchmark",tail(half),"uniform",U(one),"mixed",U(half),"base",base)
# Beyond 4 the uniform term alone dominates the target.
check(iv.exp(3*one/8)/(iv.exp(2*one)+iv.exp(-2*one)) < alpha, "tail")
# On [0,1] and [1,4] the signed integrand has |f''| <=16 by Cauchy.
# The positive part of the linear interpolant is at most the line
# through the endpoint positive parts. Every interval has width 1/N.
N = 4096
s = iv.mpf(0)
for j in range(4*N+1):
    z = cost(one*j/N)
    if z>0:
        s += z*(half if j in (0,4*N) else one)
    elif not (z<=0):
        check(z < iv.mpf("1e-22"),"unresolved positive part")
        s += iv.mpf("1e-22")
upper = base+s/N+8*one/N**2
print("Certified upper bound", upper)
check(upper < iv.mpf("0.410914"), "ceiling")
