"""UCS751 Assignment 1 - compact, verified solutions.  Run: python assignment1_solution.py"""
import math
from itertools import accumulate

# ---------------- Q1: single-server FIFO queue ----------------
print("=== Q1 ===")
iat = [0, 3, 2, 5, 1, 4, 6, 2]            # first customer arrives at t=0
svc = [4, 5, 3, 2, 6, 3, 4, 3]
arr = list(accumulate(iat))
free, rows = 0, []                         # 'free' = time server becomes free
for c, (a, s) in enumerate(zip(arr, svc), 1):
    start = max(a, free)
    idle = max(0, a - free) if c > 1 else 0
    rows.append((c, a, s, start, start + s, start - a, start + s - a, idle))
    free = start + s
print("Cust Arr Svc Start End Wait Sys Idle")
for r in rows: print("%4d %3d %3d %5d %3d %4d %3d %4d" % r)
n = len(rows)
W = sum(r[5] for r in rows); S = sum(r[6] for r in rows)
T_end = rows[-1][4]; busy = sum(svc)
print("Avg wait      =", W / n)
print("P(wait)       =", sum(r[5] > 0 for r in rows), "/", n)
print("Avg in system =", S / n)
print("Utilisation   =", busy / T_end, "(idle total =", sum(r[7] for r in rows), ")")
print("Avg queue len (time-weighted) =", W / T_end)

# ---------------- Q2: LCG ----------------
print("\n=== Q2 ===")
a, c, m, x = 9, 5, 16, 3
print("gcd(c,m)=", math.gcd(c, m), "| (a-1) mod 2 =", (a - 1) % 2, "| (a-1) mod 4 =", (a - 1) % 4)
X, R = [], []
for _ in range(8):
    x = (a * x + c) % m; X.append(x); R.append(round(x / m, 4))
print("X =", X); print("R =", R)
r5 = sorted(R[:5]); N = 5
Dp = max((i + 1) / N - r for i, r in enumerate(r5))
Dm = max(r - i / N for i, r in enumerate(r5))
D = max(Dp, Dm)
print("sorted:", r5, "D+ =", Dp, "D- =", Dm, "D =", D)
print("D < 0.565 ->", "FAIL TO REJECT H0 (uniform)" if D < 0.565 else "REJECT H0")

# ---------------- Q3: variate generation ----------------
print("\n=== Q3 ===")
U = [0.20, 0.75, 0.40, 0.85, 0.15]
print("a) Exp(mean 5):", [round(-5 * math.log(1 - u), 4) for u in U[:3]])
t = "standard Uniform[2,6]" if U[3] < 0.65 else "complex Exp(mean 10)"
st = 2 + 4 * U[4] if U[3] < 0.65 else -10 * math.log(1 - U[4])
print("b) type:", t, "-> service time =", round(st, 4))
print("c) c = max f/g =", 3, "| uniforms per accepted variate = 2 * c =", 2 * 3)

# ---------------- Q4: Petri net + Rule 90 ----------------
print("\n=== Q4 ===")
# places: A_nc, A_cs, B_nc, B_cs, mutex ; transitions: A_enter, A_exit, B_enter, B_exit
pre  = [[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1],[1,0,1,0]]
post = [[0,1,0,0],[1,0,0,0],[0,0,0,1],[0,0,1,0],[0,1,0,1]]
A = [[post[i][j] - pre[i][j] for j in range(4)] for i in range(5)]
print("Incidence matrix A (rows P1..P5, cols T1..T4):")
for r in A: print(r)
y = [0, 1, 0, 1, 1]                        # place invariant
print("y^T A =", [sum(y[i] * A[i][j] for i in range(5)) for j in range(4)], "(all zero => invariant)")
print("y.M0 =", sum(yi * mi for yi, mi in zip(y, [1, 0, 1, 0, 1])))

g = [0, 0, 0, 0, 1, 0, 0, 0, 0]
print("t=0", g)
for t_ in range(1, 4):
    g = [g[i - 1] ^ g[(i + 1) % 9] for i in range(9)]   # builds a NEW list (double buffer)
    print("t=%d" % t_, g)

# ---------------- Q5: run length ----------------
print("\n=== Q5 ===")
z, s, E = 1.96, 620, 80
n_req = (z * s / E) ** 2
print("n = (z*s/E)^2 =", round(n_req, 3), "-> runs =", math.ceil(n_req), "| extra over pilot =", math.ceil(n_req) - 40)
