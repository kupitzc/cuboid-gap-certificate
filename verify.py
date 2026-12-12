"""Read-only replay of the cuboid gap certificate. Python 3.10+, standard library."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

DIGEST = "5fa10696f1ef103125e37494f157ccf6a7909da96376a00c502db357db633357"
I, J = 26, 9
ALPHA = Q(2, 3)
BRANCHES = {
    "t_odd": ["Z2", "W_24", "W_46_t", "W_68_t"],
    "d_odd": ["Z2", "W_24", "W_36_d", "W_46_d", "W_58_d"],
}
Z2 = [(64, (0, 1, 0, 1, 0)), (1408, (1, 0, 2, 0, 0)), (1, (0, 0, 0, 0, 1))]


def check(ok, why):
    if not ok:
        raise ValueError(why)


# Sparse integer series in S and h = U/64. Keep one extra S for division.
class Series(dict):
    def __add__(self, other):
        out = self.copy()
        for ij, v in other.items():
            out[ij] = out.get(ij, 0) + v
        return Series({k: v for k, v in out.items() if v})

    def __sub__(self, other):
        return self + (-1)*other

    def __rmul__(self, n):
        return Series({k: n*v for k, v in self.items() if n*v})

    def __mul__(self, other):
        out = {}
        for (i, j), a in self.items():
            for (k, l), b in other.items():
                if i+k <= I+1 and j+l <= J:
                    key = (i+k, j+l)
                    out[key] = out.get(key, 0) + a*b
        return Series({k: v for k, v in out.items() if v})

    def div(self, n, shift=0):
        check(all(i >= shift and v % n == 0 for (i, j), v in self.items()),
              "nonexact division in Taylor series")
        return Series({(i-shift, j): v//n for (i, j), v in self.items()})

    def inverse(self):
        check(self.get((0, 0)) == 1, "inverse needs unit constant")
        x = ONE
        while True:
            residual = ONE - self*x
            if not residual:
                return x
            x = x + x*residual

    def sqrt(self):
        check(self.get((0, 0)) == 1, "square root needs unit constant")
        # Fixed point for sqrt(1+g) = 1+b. Each pass gains a total degree.
        b = Series()
        for _ in range(I+J+1):
            b = (self - ONE - b*b).div(2)
        check((ONE+b)*(ONE+b) == self, "square root residual")
        return ONE+b


ONE = Series({(0, 0): 1})
S = Series({(1, 0): 1})
U = Series({(0, 1): 64})


def coordinates():
    # Directly from k/P. No quadratic-root recurrence or nullspace search.
    q = S*U
    F = ONE-q
    e = 16*S*((ONE-S)*(ONE-S)).inverse()
    H = F+e
    T = F.sqrt() + (F*F-q*e).sqrt()
    numerator = (4*H*H-T*T).div(128, shift=1)
    inv_y = H*H*numerator.inverse()
    x = ONE-inv_y
    ell = S*x + U*(ONE-S)*(ONE-S)*inv_y
    return x, ell


def interval(series, p, r, alpha=ALPHA):
    # Include every nonzero term, and the two corners dominating the omitted tail.
    lo, hi = Q(0), Q(1)
    support = [(i, j) for i, j in series if i <= I and j <= J]
    for i, j in support + [(I+1, 0), (0, J+1)]:
        b = (p+Q(j, 2))*alpha + r-2*i-j
        slope = 2*i-3*j
        if slope > 0:
            hi = min(hi, -b/slope)
        elif slope < 0:
            lo = max(lo, -b/slope)
        else:
            check(b < 0, "constant exponent fails")
    check(lo < hi, "empty interval")
    return lo, hi


def replay(data):
    check(data["alpha"] == str(ALPHA) and data["polydisk_radius"] == "1/256", "parameters")
    records = {w["name"]: w for w in data["polynomials"]}
    names = set().union(*BRANCHES.values())
    check(set(records) == names-{"Z2"} and len(data["polynomials"]) == 6, "witness set")
    x, ell = coordinates()
    basis = {(0, 0): ONE}
    bounds = {}
    total = 0
    for name in ["Z2", *records]:
        rec = records.get(name)
        if rec is None:
            p, r, terms = 1, 2, Z2
        else:
            p, r = rec["P"], rec["R"]
            terms = [(int(c), exps) for c, exps in rec["terms_N_t_d_M_Ld"]]
        check(0 < p <= 6 and 0 < r <= 8 and r % 2 == 0, name+" weight")
        form = [0]*(r//2+1)
        series = Series()
        for coeff, exps in terms:
            n, t, d, b, c = exps
            check(all(type(a) is int and a >= 0 for a in exps) and d % 2 == 0
                  and n+b+c == p and t+d+b+2*c == r, name+" monomial")
            form[d//2+c] += coeff
            if (b, c) not in basis:
                value = ONE
                for factor in [x]*b + [ell]*c:
                    value = value*factor
                basis[b, c] = value
            series = series + Series({(d//2, 0): coeff})*basis[b, c]
        sides = [k for k, chain in BRANCHES.items() if name in chain]
        form = [v % 512 for v in form]
        lo, hi = bounds[name] = interval(series, p, r)
        if rec:
            check(rec["parity"] == ("both" if len(sides) == 2 else sides[0]), name+" parity")
            check(rec["mod512_poly"] == {str(i): v for i, v in enumerate(form)}, name+" form")
            check((rec["blo"], rec["bhi"]) == (str(lo), str(hi)), name+" interval")
            leads = []
            for j in range(J+1):
                for i in range(I+1):
                    if (i, j) in series:
                        leads.append([i, j, str(Q(series[i, j], 64**j))])
                        break
            check(leads == rec["leading_terms"], name+" leading terms")
        # Enumerate all ordered pairs directly. The omitted N^p is a unit.
        powers = [[pow(v, k, 512) for k in range(0, r+1, 2)] for v in range(512)]
        for side in sides:
            odd = int(side == "t_odd")
            for t, d in product(range(odd, 512, 2), range(1-odd, 512, 2)):
                residue = sum(a*powers[t][-1-m]*powers[d][m] for m, a in enumerate(form))
                check(residue % (256 if name == "Z2" else 512), name+" modular zero")
                total += 1
        print(f"{name:7} ({p},{r})  ({lo}, {hi})  {len(terms):2} terms  {len(sides)*65536} pairs")
    for side, chain in BRANCHES.items():
        rows = [[n, *map(str, bounds[n])] for n in chain]
        check(data[side+"_chain"] == rows, side+" chain")
        reach = Q(1, 8)
        for n in chain:
            lo, hi = bounds[n]
            check(lo < reach < hi, side+" open interval gap")
            reach = hi
        check(reach > Q(5, 9), side+" endpoint")
    print(f"PASS  {total} witness/pair checks. Both open covers contain [1/8, 5/9].")


if __name__ == "__main__":
    raw = Path(__file__).with_name("archimedes_certificate.json").read_bytes()
    check(sha256(raw).hexdigest() == DIGEST, "certificate SHA-256 mismatch")
    print("SHA-256", DIGEST)
    replay(json.loads(raw))
