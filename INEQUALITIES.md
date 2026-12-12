# Real inequalities for the cubic and square-gap bounds

Each file in `smt/` asserts the existence of a real counterexample to one polynomial inequality. All nine queries returned `unsat` with Z3 4.13.3 and 5.5.0 in separate contexts. To repeat with the Z3 command line, run the following from the directory containing `smt/`.

```sh
for f in smt/*.smt2; do printf '%s  ' "$f"; z3 "$f"; done
```

The queries cover real inequalities. The integer hypotheses and the identities connecting the queries are explained below. No finite search over triples is needed for the statements made here.

## Common assumptions

Take positive odd integers $u<v<w$, set $A=v^2-u^2$, $B=uv$, $P=Bw$, $C=w^2+A$, and require $D=B^2-Aw^2>0$. Assume $Q=P^2-DC$ is a square, so $k=P-\sqrt Q$ is an integer with $1\le k\le P$. Put $X=PC/k=a^2$, $h=X/P$ and $N=4Ak^2-D^2$.

Since $Av^2<Aw^2<B^2$, we have $A<u^2$, $v^2<2u^2$ and $w^2>v^2>2A$. Odd spacing gives $A\ge4(u+1)$. For $u=1,3$ even the smallest possible $v$ fails $v^2<2u^2$. For $u=5$ only $v=7$ remains and $24\cdot9^2>5^2\cdot7^2$ excludes all $w\ge9$.

## Cubic bound

Use $x=A/u^2$, $q=D/B^2$, both strictly between zero and one. Assume $X^2\ge c^4u^{12}$ for contradiction. In the files, `T1` has $(u_{\min},c^4)=(7,80/287)$ and `T1b` has $(5001,289/10000)$.

| File stems | Consequence of the checked inequality |
|---|---|
| `T1_B1`, `T1b_B1` | $(1+x)(1+x+x^2)^2<c^4x^2u^4$ gives $B^2C^2<c^4u^{12}\le X^2$, hence $k/w=BC/X<1$. |
| `T1_B2`, `T1b_B2` | $(1+x)^4<4c^4x^6u^8$ gives $D=P(2P-k)/X<2(1+x)^2/(xc^2)<4A^2$. |
| `T1b_C1a` | For $3/250\le x<1$, $c^4x^3\cdot5001^2>(1+x)^2(1+x+x^2)^2$. This conflicts with $X^2\le P^2 C^2$, forcing $x<3/250$. |
| `T1_C`, `T1b_C1b` | $F<287c^4$ for $0<x<1$ and $0<x<3/250$ respectively, in both cases with $0<q<1$. |

Here $P^2=(1-q)(1+x)^2u^6/x$, $C=((1-q)(1+x)+x^2)u^2/x$ and $F=8(1-q)^2(1+x)^3+4(1-q)(1+x)^2x^2$. B1 supplies a sufficient condition. The exact comparison for $k<w$ uses $X^2$.

Using $k(2P-k)=DC$ gives

$$
Nh^2=8A^2w^2+4A^3-2D(w^2-A)+k^2.
$$

The right side is positive because $D<4A^2$. Also $2D(w^2-A)>w^2>k^2$ uses the integer bound $D\ge1$. Thus

$$
0<N<(8A^2w^2+4A^3)/h^2=u^{12}F/X^2<287.
$$

To finish, `extras.py` enumerates residue classes of $(u,v,w,k)$ subject only to $k(2P-k)=DC$ modulo each of 32, 9 and 25. It imposes odd gaps modulo 32. For each modulus this gives a superset of the possible residues of $N$. The first positive integer allowed by all three sets is 287, a contradiction.

The large-$u$ coefficient is $(289/10000)^{1/4}=0.41231056256\ldots$. Here that inequality applies only to $u\ge5001$.

## Square gaps

If $u=m_u^2$ and $v=m_v^2$, odd spacing gives $m_v\ge m_u+2$. The file `T4_A` proves $A>8m_u^3$, and `T4_PC` proves $4A^3(PC)^2<9B^8$ under $A,B>0$, $w^2>2A$, $Aw^2<B^2$. Consequently, using $B^2<2u^4$,

$$
a^4=X^2\le (PC)^2<\frac{9\cdot16}{4\cdot8^3}u^{16-9/2}
=\frac9{128}u^{23/2}.
$$

This proves the conditional square-gap estimate. The queries do not address the arithmetic classification of gaps in primitive cuboids.
