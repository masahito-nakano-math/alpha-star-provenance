"""Direct (p,r) certificate for the scalar maximum. Python standard library only.
Every interval endpoint is an integer divided by 2**160. No floating point.
Candidate center is fixed rational data, not an assumed solution.
"""
from fractions import Fraction as F
from math import isqrt
import json
from pathlib import Path
S=1<<160
class I:
    def __init__(self,a=0,b=None,raw=False):
        if raw: self.a,self.b=a,b; return
        a=F(a); b=a if b is None else F(b)
        self.a=a.numerator*S//a.denominator
        self.b=-((-b.numerator*S)//b.denominator)
        assert self.a<=self.b
    def __add__(self,o):
        o=asI(o); return I(self.a+o.a,self.b+o.b,True)
    __radd__=__add__
    def __neg__(self): return I(-self.b,-self.a,True)
    def __sub__(self,o): return self+-asI(o)
    def __rsub__(self,o): return asI(o)+-self
    def __mul__(self,o):
        o=asI(o); v=[x*y for x in (self.a,self.b) for y in (o.a,o.b)]
        return I(min(v)//S,-((-max(v))//S),True)
    __rmul__=__mul__
    def __truediv__(self,o):
        o=asI(o); assert o.a>0 or o.b<0
        lo=min(x*S//y for x in (self.a,self.b) for y in (o.a,o.b))
        hi=max(-((-x*S)//y) for x in (self.a,self.b) for y in (o.a,o.b))
        return I(lo,hi,True)
    def sqrt(self):
        assert self.a>=0
        a=isqrt(self.a*S); b=isqrt(self.b*S)
        return I(a,b+(b*b<self.b*S),True)
    def mag(self): return max(abs(self.a),abs(self.b))
    def record(self):
        return {'lo_numerator':str(self.a),'hi_numerator':str(self.b),'denominator':str(S),'decimal_lo':dec(self.a,False),'decimal_hi':dec(self.b,True)}
def asI(x): return x if isinstance(x,I) else I(x)
def dec(n,up):
    scale=10**35; v=-((-n*scale)//S) if up else n*scale//S
    return ('-' if v<0 else '')+str(abs(v)//scale)+'.'+str(abs(v)%scale).zfill(35)
P=16; N=32; zero=I(0); one=I(1)
def const(x): return [asI(x)]+[zero]*P
def add(a,b): return [x+y for x,y in zip(a,b)]
def neg(a): return [-x for x in a]
def mul(a,b): return [sum((a[j]*b[k-j] for j in range(k+1)),zero) for k in range(P+1)]
def inv(a):
    b=[one/a[0]]
    for k in range(1,P+1): b.append(-sum((a[j]*b[k-j] for j in range(1,k+1)),zero)/a[0])
    return b
def sqrt(a):
    b=[a[0].sqrt()]
    for k in range(1,P+1): b.append((a[k]-sum((b[j]*b[k-j] for j in range(1,k)),zero))/(2*b[0]))
    return b

def jets(p,r,b,t):
    d=b-r; v=[r+d*t,d]+[zero]*(P-1)
    w=sqrt(add(const(1+r*r),neg(mul(v,v))))
    W=add(add(v,w),const(-p-r)); assert W[0].a>0
    i=inv(W); i2=mul(i,i)
    return mul(v,i),mul(v,i2),mul(add(v,const(-r)),i2)

def integrate(p,r):
    b=((1+r*r)/2).sqrt(); d=b-r; h=F(1,2*N); sums=[zero]*3
    for j in range(N):
        jp=jets(p,r,b,I(F(2*j+1,2*N)))
        jr=jets(p,r,b,I(F(j,N),F(j+1,N)))
        for k in range(3):
            val=sum((jp[k][i]*I(2*h**(i+1)/F(i+1)) for i in range(0,P,2)),zero)
            rem=I(jr[k][P].mag(),jr[k][P].mag(),True)*I(2*h**(P+1)/F(P+1))
            sums[k]=sums[k]+val+I(-rem.b,rem.b,True)
    return [x*d for x in sums]

def hessian(p,r,n=128):
    # Integrals H,Hp,Hpp,J,Jp,Jr (partial integrand derivative only).
    b=((1+r*r)/2).sqrt(); d=b-r; bp=r/(2*b); B=2*b-p-r
    sums=[zero]*6
    for j in range(n):
        v=r+d*I(F(j,n),F(j+1,n)); w=(1+r*r-v*v).sqrt()
        W=v+w-p-r; assert W.a>0
        i=one/W; i2=i*i; i3=i2*i
        terms=[v*i,v*i2,2*v*i3,(v-r)*i2,2*(v-r)*i3,-i2+2*(v-r)*(1-r/w)*i3]
        sums=[a+c for a,c in zip(sums,terms)]
    H,Hp,Hpp,J,Jp,Jr=[x*d/n for x in sums]
    Hr=J-r/(2*B)
    Hpr=Jp-r/(2*B*B)
    Hrr=Jr+(b-r)*bp/(B*B)-one/(2*B)+r*(2*bp-1)/(2*B*B)
    return (-2-12*p*H+4*(1-3*p*p)*Hp+2*p*(1-p*p)*Hpp,
            2*(1-3*p*p)*Hr+2*p*(1-p*p)*Hpr,
            2*p*(1-p*p)*Hrr)

def main():
    pc=F('0.291137169108758149497661'); rc=F('0.264004313700821337754422')
    R=F(1,10**12); m=F(1,4)
    assert 0<pc-R<pc+R<F(1,2) and 0<rc-R<rc+R<F(1,2)
    p,r=I(pc),I(rc); b=((1+r*r)/2).sqrt(); B=2*b-p-r
    H,Hp,J=integrate(p,r)
    Gp=-2*p+2*(1-3*p*p)*H+2*p*(1-p*p)*Hp
    Gr=2*p*(1-p*p)*(J-r/(2*B))
    V=(1-p*p)*(1+2*p*H)
    pp,pr,rr=hessian(I(pc-R,pc+R),I(rc-R,rc+R))
    assert F(pp.b,S)<=F("-1.55") and F(pr.mag(),S)<=F("0.102") and F(rr.b,S)<=F("-0.526")
    # Gershgorin / 2|ab|<=a^2+b^2: Hessian <= -m Id.
    assert F(pp.b+pr.mag(),S)<=-m and F(rr.b+pr.mag(),S)<=-m
    # L1 gradient bound is also an L2 bound. Interior maximum on ball of radius R.
    g=F(Gp.mag()+Gr.mag(),S)
    assert g<=F("2.22e-25") and g<m*R/2
    # Along line from center to maximum, quadratic upper bound: g^2/(2m).
    error=I(g*g/(2*m)); enclosure=I(V.a,V.b+error.b,True)
    result={'status':'certified','precision_bits':160,'taylor_degree':P-1,'taylor_cells':N,'hessian_cells':128,
            'center_p':str(pc),'center_r':str(rc),'radius':str(R),'strong_concavity_m':str(m),
            'gradient_p':Gp.record(),'gradient_r':Gr.record(),'gradient_l1_upper':I(g).record(),
            'hessian_pp':pp.record(),'hessian_pr':pr.record(),'hessian_rr':rr.record(),
            'center_value':V.record(),'stationarity_value_correction':error.record(),'value':enclosure.record()}
    assert F(enclosure.b-enclosure.a,S)<F(1,10**20)
    assert F(enclosure.a,S)>=F("1.06140974539249220602170967506781424")
    assert F(enclosure.b,S)<=F("1.06140974539249220602170967506812437")
    rounded=F("1.061409745392492206021709675068")
    assert rounded-F(1,2*10**30)<F(enclosure.a,S)<=F(enclosure.b,S)<rounded+F(1,2*10**30)
    out=Path(__file__).with_name('results.json'); out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
if __name__=='__main__': main()
