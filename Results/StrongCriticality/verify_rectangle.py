"""Directed integer interval checks for the two unequal orientations.
Run with standard Python 3. No external packages or data files.
"""
from math import isqrt, factorial
from functools import lru_cache
if not __debug__: raise RuntimeError("Enable assertions")
S=10**22

class I:
    __slots__=('l','h')
    def __init__(self,l,h):
        assert l<=h
        self.l=l;self.h=h
    def __neg__(a): return I(-a.h,-a.l)
    def __add__(a,b):
        if type(b)==int: return I(a.l+b*S,a.h+b*S)
        return I(a.l+b.l,a.h+b.h)
    __radd__=__add__
    def __sub__(a,b): return a+(-b)
    def __rsub__(a,b): return -a+b
    def __mul__(a,b):
        if type(b)==int:
            return I(a.l*b,a.h*b) if b>=0 else I(a.h*b,a.l*b)
        if a.l>=0 and b.l>=0:return I(a.l*b.l//S,-(-a.h*b.h//S))
        m=(a.l*b.l,a.h*b.l,a.l*b.h,a.h*b.h)
        return I(min(m)//S,-(-max(m)//S))
    __rmul__=__mul__
    def __truediv__(a,b):
        if type(b)==int:
            assert b>0
            return I(a.l//b,-(-a.h//b))
        assert b.l>0
        return I(a.l*S//(b.h if a.l>=0 else b.l),
                 -(-a.h*S//(b.l if a.h>=0 else b.h)))
    def __rtruediv__(a,b): return rat(b)/a
    def __repr__(a): return str((a.l/S,a.h/S))
def rat(n,d=1):return I(n*S//d,-(-n*S//d))
def rng(a,b):return I(a.l,b.h)
def root(x):return I(isqrt(x.l*S),isqrt(x.h*S)+1)
def sq(x):return x*x
def atan(x):
    assert x.l>=0 and x.h*10<=8*S
    t=x/(1+root(1+x*x))
    a=t;u=t
    for i in range(1,33):
        a=-a*t*t
        u+=a/(2*i+1)
    return 2*rng(u-a*t*t/67,u)
half=rat(1,2)
def check_J():
    for i in range(150):
        P=rng(rat(i,300),rat(i+1,300));R=root(1-P*P)
        for k in range(200):
            x=rng(rat(k,200),rat(k+1,200))
            p=P*x;A=root(1-p*p)
            h=P*P*(1-x*x)*(1/(root(rat(3,4)-p*p)+root(rat(3,4)-P*P))-1/(A+R))
            pg=x*h/(A*A*A*(1/R+x/A))
            assert (2*A*pg).h<S
            assert (1-sq(sq(p))/8+4*A*A*pg/(1-2*A*pg)/3).h<1009*S//1000,(P,x)
@lru_cache(None)
def mass(H):
    P=I(H,H);R=root(1-P*P);d=root(1-2*P*P)
    return 2*((R*atan(P/R)-P+P*P*P/3)*atan(P/d)
              -P*((R*R+2)*atan(P/d)-P*d)/3+2*atan(P*P/d)/3)/sq(sq(sq(P)))
# Lower bound for the chord coefficients divided by P^2
def chord(lo):
    R=root(1-lo*lo)
    D=(atan(lo/R)/lo-1)/(lo*lo) if lo.l else rat(1,6)
    return (D*(1+R)+1/(1+R))/(2*R),(D+1/(1+R))/(2*R*R)
def trigrem(w):
    # (1-cos(w))/w^2, (w-sin(w))/w^3
    assert 0<=w.l<=w.h<S
    c=half;v=rat(1,6)
    a=c;b=v
    for i in range(1,9):
        a=-a*w*w/((2*i+1)*(2*i+2)); c+=a
        b=-b*w*w/((2*i+2)*(2*i+3)); v+=b
    return rng(c-rat(1,factorial(20)),c),rng(v-rat(1,factorial(21)),v)

def block(H,r,first):
    # H is the larger half edge. P=rH, x=p/P.
    P=H*r;R=root(1-P*P);j=rat(824 if r.h<925*S//1000 else 810,1000)
    if r.l<=j.h:return 0
    z0=j/r;A0=root(1-sq(j*H));c0=(1-z0*z0)/(A0+R)
    if (1/R-z0/A0).l<=0:return 0
    h=I(H.h,H.h);p1=I(P.h,P.h)
    # upper bound on theta/H by monotonicity
    theta0=atan(h/root(1-h*h-p1*p1))/h
    theta=I(theta0.h,theta0.h)
    assert (theta*h).h<616*S//1000
    k0,k1=chord(I(P.l,P.l))
    def k(x):return k0-(k0-k1)*x*x
    K=k(z0)
    alpha=rat(504,1000)+rat(24,100)*(rat(1,4)-H*H)
    target=mass(H.h)*(alpha if first else sq(sq(r))*r-alpha)
    if target.h<=0:return 1
    r2=r*r;r5=r2*r2*r
    def cell(left,right):
        x=rng(left,right);p=x*P;A=root(1-p*p)
        c=(1-x*x)/(A+R)
        W=(A+R)/(A*R*(A+x*R)*(1/R-z0/A0))
        Wlow=min(S*S//c.h,W.l)
        L=k(x)+K*c0*I(Wlow,Wlow)-c0/(A*R)
        M=4*A*A*R*k(x)/(A+R)-2*c/(3*R)
        u=rat(1009,1000)-p*p/2-rat(1,6)
        assert u.l>71*S//100 and u.h<85*S//100
        # exact ratio range (R/A)^2 = (1-P^2)/(1-x^2 P^2)
        z=rng(root((1-sq(p1))/(1-sq(left*p1))),root((1-sq(I(P.l,P.l)))/(1-sq(right*I(P.l,P.l)))))
        def tests(w,full=False):
            angle=H*w
            coR,snR=trigrem(angle)
            si=w*(1-angle*angle*snR)
            co=1-angle*angle*coR
            V=root(1-sq(z*H*si))
            rho=(1+z)/(V+z*co)
            rho1=(sq(z*si)/(1+V)+z*w*w*coR)/(V+z*co)
            U=u*rho1+rho*sq(theta-w)/(18*(u-rat(2,3)))
            gap=(r2*L-U).l>10**16
            if full: return gap
            return gap and M.l>0 and (r5*c*M*(rho1*si-w*w*w*snR)).l>target.h
        if tests(theta,True):return True
        if c.l<=0 or M.l<=0:return False
        # Find a candidate angle with floating point, verify independently
        import math
        z1=z.h/S; u1=u.h/S; H1=H.h/S;T=theta.h/S
        limit=(r2*L).l/S
        lo=.45;hi=T
        for _ in range(14):
            mid=(lo+hi)/2
            y=H1*mid
            rho=(1+z1)/(math.sqrt(1-(z1*math.sin(y))**2)+z1*math.cos(y))
            if u1*(rho-1)/(H1*H1)+rho*(T-mid)**2/(18*(u.l/S-2/3)) <limit:lo=mid
            else:hi=mid
        for delta in [.00015,.0005,.0015,.004,.009,.019,.04]:
            w=rat(int((lo-delta)*10**6),10**6)
            if 0<w.l and w.h<theta.l and tests(w):return True
        return False
    def prove(i,n):
        if cell(rat(i,n),rat(i+1,n)):return 1
        if n>=2048:return 0
        m=prove(2*i,2*n)
        if not m:return 0
        w=prove(2*i+1,2*n)
        return m+w if w else 0
    return prove(0,1)
def go(H,r,first,depth=0):
    v=block(H,r,first)
    if v:return (1,v)
    assert depth<26,(H,r)
    onh=first or (H.h-H.l)*H.h>2*S*(r.h-r.l)
    a=H if onh else r
    m=(a.l+a.h)//2
    b,c=I(a.l,m),I(m,a.h)
    def sub(y):return go(y if onh else H,r if onh else y,first,depth+1)
    n,k=sub(c);o,l=sub(b)
    return (n+o,k+l)
if __name__=='__main__':
    check_J()
    print('J passed')
    print('First orientation',go(I(0,S//2),rat(1),True))
    assert 87**5*1000<504*100**5
    for i in range(99,86,-1):
        print(i,go(I(0,S//2),rng(rat(i,100),rat(i+1,100)),False),flush=True)
    print("All checks passed")
