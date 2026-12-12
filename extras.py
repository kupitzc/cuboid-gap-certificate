"""Optional arithmetic and Z3 checks for the separate explicit inequalities."""
from collections import defaultdict
from itertools import product
from pathlib import Path
import subprocess
import sys


def possible(m):
    # Work with k directly. Every actual triple satisfies k(2P-k) = DC.
    values = range(1 if m == 32 else 0, m, 2 if m == 32 else 1)
    roots = defaultdict(list)
    for p, k in product(range(m), repeat=2):
        roots[p, k*(2*p-k) % m].append(k)
    result = set()
    for u, v, w in product(values, repeat=3):
        a = v*v-u*u
        d = u*u*v*v-a*w*w
        for k in roots[u*v*w % m, d*(w*w+a) % m]:
            result.add((4*a*k*k-d*d) % m)
    return result


def main():
    allowed = {m: possible(m) for m in (32, 9, 25)}
    for m, residues in allowed.items():
        print(m, sorted(residues))
    first = next(n for n in range(1, 7201) if all(n % m in r for m, r in allowed.items()))
    if first != 287:
        raise ValueError(first)
    print("First locally allowed positive N =", first)
    files = sorted(Path(__file__).resolve().with_name("smt").glob("*.smt2"))
    if len(files) != 9:
        raise ValueError("expected nine solver inputs")
    for f in files:
        proc = subprocess.run([sys.argv[1] if len(sys.argv) > 1 else "z3", str(f)],
                              capture_output=True, text=True, check=True, timeout=60)
        if proc.stdout.strip() != "unsat" or proc.stderr.strip():
            raise ValueError((f.name, proc.stdout, proc.stderr))
        print(f.name, "unsat")


if __name__ == "__main__":
    main()
