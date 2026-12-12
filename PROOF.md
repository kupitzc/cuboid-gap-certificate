# A bound on the smaller diagonal gap

## 1. Statement and reduction

Take positive odd integers $u<v<w$. Define

$$
A=v^2-u^2,\quad B=uv,\quad P=Bw,\quad C=w^2+A,\quad D=B^2-Aw^2.
$$

Suppose $X>w^2$ is rational and satisfies

$$
f(X)=DX^2-2P^2X+P^2C=0.
$$

**Claim.** As $u$ tends to infinity through these data, $a=\sqrt X=O(u^{17/6})$.

To see the geometric case, take a primitive perfect cuboid. Two odd edges would give a face diagonal whose square is 2 modulo 4, and three even edges would violate primitivity. Write $a$ for the odd edge, $x_0>y_0$ for the others, $z$ for the diagonal across those two edges and $s$ for the space diagonal. The even edges cannot be equal since $\sqrt2$ is irrational. Define

$$
u=s-z,\qquad v=\sqrt{a^2+x_0^2}-x_0,\qquad w=\sqrt{a^2+y_0^2}-y_0 .
$$

These are positive odd integers. For $X=a^2$, the decreasing function $g(b)=X/b-b$ takes the values $2z,2x_0,2y_0$ at $u,v,w$. This gives $u<v<w$, $X>w^2$ and, on expanding $P^2(g(v)^2+g(w)^2-g(u)^2)$, the equation above. Finally $s+z=a^2/u$, so the claim is equivalent in this setting to $s+z=O(a^{28/17})$.

Since $C<2w^2<2X$, the equation forces $D>0$. Consequently $Av^2<Aw^2<B^2$, hence $A<u^2$, $v^2<2u^2$ and $w^2>2A$. Each fixed $u$ allows finitely many pairs. Also

$$
f(w^2)=-Aw^2(w^4-B^2)<0,\qquad Q=P^2-DC=A(w^2-u^2)(w^2+v^2).
$$

Thus $X$ is the larger root. Put $k=PC/X=P-\sqrt Q$. Then $k(2P-k)=DC$, so $k$ is a rational root of a monic integer polynomial and $1\le k<P$. Equivalently one may require $D>0$ and $Q$ square, taking this larger root.

## 2. What failure would force

Set $t=(v+u)/2$ and $d=(v-u)/2$. They have opposite parity, $A=4dt$, $B=t^2-d^2$, and $t\asymp u$. Failure would give a sequence with $t\to\infty$ and $X/t^{17/3}\to\infty$. From $w^2<B^2/A$, $C<3w^2/2$ and $k\ge1$ we get

$$
X\le PC\ll t^{13/2}d^{-3/2},\qquad d=o(t^{5/9}).
$$

Use the variables

$$
S=d^2/t^2,\quad e=A^2/B^2=16S/(1-S)^2,\quad
q=D/B^2,\quad U=q/S,\quad F=1-q,\quad H=F+e.
$$

Here $S\to0$. Since $D=P(2P-k)/X<2B^4/(AX)$,

$$
q/e=D/A^2\ll t^5/(d^3X)\to0,\qquad U\to0 .
$$

Write $r=k/P=C/X$ and $N=4Ak^2-D^2$. The equations $Aw^2=B^2F$ and $AC=B^2H$ give

$$
r=1-\sqrt{1-qH/F}=O(q),\qquad
y=\frac{N}{4Ak^2}=1-\frac{F(1-r/2)^2}{H^2}=2e+O(e^2+q).
$$

In particular $y\sim2e>0$ eventually. Using $D=(2-r)B^4F/(AX)$ and $B\sim t^2$ now gives

$$
N=\frac{yD^2}{1-y}\sim\frac{8B^6}{X^2}\sim\frac{8t^{12}}{X^2}=o(t^{2/3}),
\qquad U\sim\frac{\sqrt N}{4\sqrt2\, t d^3}.
$$

The last equivalence follows from $D^2\sim N/(32S)$. Since $D\equiv d^4\pmod t$, we have $t\mid N+d^8$. Eventual positivity forces $d^8\ge t-N>t/2$. Passing to a subsequence with fixed parity, we may therefore suppose

$$
\beta_n=\log_{t_n}d_n\longrightarrow\beta_*\in[1/8,5/9].
$$

## 3. Two exact coordinates

Define $b=512k^2$, $M=Nt-bd^3$ and

$$
L=\frac{Md+bD}{t}=Nd+b(t^3-2d^2t-4dw^2).
$$

Thus $M,L$ are integers. With $Y=y/(32S)=Nt/(bd^3)$, set

$$
x=\frac{M}{Nt}=1-\frac1Y,\qquad
\ell=\frac{Ld}{Nt^2}=Sx+U(1-S)^2/Y .
$$

Substitution of the smaller root for $r$ gives the direct formula used in the checker,

$$
T=\sqrt F,\qquad V=\sqrt{F^2-qe},\qquad
Y=\frac{4H^2-(T+V)^2}{128 S H^2}.
$$

Take both square roots equal to 1 at the origin. The numerator vanishes when $S=0$ for every $U$, so division by $S$ is removable. The resulting $Y(0,0)=1$ gives convergent Taylor series for $x,\ell$ in a neighborhood of zero. Local convergence suffices for the proof.

**An explicit neighborhood.** On $|S|,|U|\le h=1/256$, we have $|q|\le h^2$ and $|e|\le16h/(1-h)^2<0.063$. Both radicands and $H$ have positive real part. The factor $2H+T+V$ does too. For the other factor,

$$
\frac{2H-T-V}{S}=\frac{32}{(1-S)^2}-2U+\frac{U}{1+T}+\frac{U(2-q+e)}{1+V}.
$$

Its distance from 32 is at most $32(2h+h^2)/(1-h)^2+h(5+h^2+0.063)<1$. Thus $Y$ is nonzero throughout this closed polydisk after removal of the singularity. This argument avoids any inference from a lower bound on the modulus of a complex number to a lower bound on its real part.

## 4. Integer witnesses

A monomial $N^n t^m d^a M^b (Ld)^c$ has weights $p=n+b+c$, $R=m+a+b+2c$. Here $a,b$ are local exponent indices and $a$ is even. Dividing by $N^p t^R$ leaves $S^{a/2}x^b\ell^c$. Each coefficient and exponent vector in the JSON uses that order. There is one additional witness,

$$
Z_2=64Mt+1408Nd^2+Ld.
$$

Modulo 512 we have $M\equiv Nt$ and $Ld\equiv Nd^2$. Also $N$ is odd because $D$ is odd. After removing the unit $N^p$, each monomial reduces to $t^{R-a-2c}d^{a+2c}$. For each row and parity below the checker tests the entire binary form at the $256^2$ ordered pairs. For $Z_2$ it even checks nonvanishing modulo 256. Hence each applicable witness $W$ is an integer of magnitude at least one.

## 5. Why finitely many coefficients suffice

Consider a term $S^i U^j$ in $W/(N^p t^R)$. By Section 2, the corresponding term of $W$ is bounded up to a constant by $t^{E(i,j;\beta_n)}$, where

$$
E(i,j;\beta)=\frac23(p+j/2)+R-2i-j+(2i-3j)\beta .
$$

The checker expands through $0\le i\le26$, $0\le j\le9$. It substitutes $U=64h'$ to use integral series coefficients, computes both square roots by iteration of $b\mapsto(g-b^2)/2$ for $\sqrt{1+g}=1+b$, and checks each residual exactly. One extra power of $S$ is retained before division by $S$. Inverses are computed by cancelling their residual. Rescaling by $64^{-j}$ recovers coefficients in the original variables.

Absolute convergence on a smaller fixed polydisk bounds the omitted series by $O(|S|^{27}+|U|^{10})$. After multiplication by $N^p t^R$ its two bounds correspond to $(27,0)$ and $(0,10)$. For every retained nonzero coefficient and both tail bounds the checker intersects the strict linear inequalities $E<0$ with $0<\beta<1$. Exact rational arithmetic gives the following open intervals.

| Witness | $(p,R)$ | Parity used | Interval |
|---|---|---|---|
| **Z2** | $(1,2)$ | Both | $(0,1/3)$ |
| **W_24** | $(2,4)$ | Both | $(4/21,4/9)$ |
| **W_46_t** | $(4,6)$ | Odd $t$ | $(2/5,14/27)$ |
| **W_68_t** | $(6,8)$ | Odd $t$ | $(20/39,32/57)$ |
| **W_36_d** | $(3,6)$ | Odd $d$ | $(2/5,14/27)$ |
| **W_46_d** | $(4,6)$ | Odd $d$ | $(1/2,6/11)$ |
| **W_58_d** | $(5,8)$ | Odd $d$ | $(8/15,22/39)$ |

In either parity, the intervals overlap strictly and cover $[1/8,5/9]$, including both endpoints. Pick one witness with $\beta_*$ in its interior. All finitely many exponents for it are then bounded above by a fixed negative number for large $n$. The witness tends to zero, contradicting its integer lower bound. This proves the claim.
