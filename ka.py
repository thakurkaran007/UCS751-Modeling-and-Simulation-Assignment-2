"""UCS751 Assignment 2 - compact, verified solutions.  Run: python assignment2_solution.py"""
import math, statistics as st

# ---------------- Q1: (M, N) inventory, M=12, N=4 ----------------
print("=== Q1 ===")
M, N = 12, 4
demand = [4, 2, 3, 2, 3, 4, 1, 2, 5, 3, 2, 1]
lead = {4: 1, 8: 2, 12: 0}                      # lead time on review days
arrivals = {}                                    # day -> qty arriving at start of day
inv, tot_end, lost, orders, hold = 12, 0, 0, 0, 0
print("Day Recv Begin Dem End Short Order(qty,L)")
for d, dem in enumerate(demand, 1):
    recv = arrivals.get(d, 0)
    begin = inv + recv
    end = max(0, begin - dem)
    short = max(0, dem - begin)
    order = ""
    if d % N == 0:                               # review day: nothing outstanding at review time
        q = M - end
        arrivals[d + lead[d] + 1] = q
        orders += 1
        order = "%d, L=%d (arrives day %d)" % (q, lead[d], d + lead[d] + 1)
    print("%3d %4d %5d %3d %3d %5d  %s" % (d, recv, begin, dem, end, short, order))
    inv = end; tot_end += end; lost += short
D = sum(demand)
print("Avg ending inventory =", round(tot_end / 12, 4))
print("Service level        =", D - lost, "/", D, "=", round((D - lost) / D, 4))
cost = 120 * orders + 3 * tot_end + 25 * lost
print("Cost = 120*%d + 3*%d + 25*%d = %d" % (orders, tot_end, lost, cost))

# ---------------- Q2: Chi-square and runs up/down ----------------
print("\n=== Q2 ===")
R = [0.32, 0.58, 0.74, 0.89, 0.45, 0.61, 0.23, 0.14, 0.67, 0.82,
     0.91, 0.50, 0.38, 0.71, 0.85, 0.42, 0.19, 0.63, 0.77, 0.28]
n = len(R)
O = [sum(lo <= r < hi for r in R) for lo, hi in [(0, .25), (.25, .5), (.5, .75), (.75, 1.01)]]
E = n / 4
chi = sum((o - E) ** 2 / E for o in O)
print("Observed", O, "Expected", E, "chi2 =", round(chi, 4), "-> reject" if chi > 7.815 else "-> fail to reject H0")
signs = ["+" if b > a else "-" for a, b in zip(R, R[1:])]
a_runs = 1 + sum(s != t for s, t in zip(signs, signs[1:]))
mu, var = (2 * n - 1) / 3, (16 * n - 29) / 90
Z = (a_runs - mu) / math.sqrt(var)
print("Signs:", " ".join(signs))
print("runs a =", a_runs, "mu =", round(mu, 4), "var =", round(var, 4), "Z0 =", round(Z, 4),
      "-> reject" if abs(Z) > 1.96 else "-> fail to reject H0")

# ---------------- Q3: variates ----------------
print("\n=== Q3 ===")
U = [0.25, 0.60, 0.45, 0.72, 0.90, 0.55]
r = math.sqrt(-2 * math.log(U[0]))
Z1, Z2 = r * math.cos(2 * math.pi * U[1]), r * math.sin(2 * math.pi * U[1])
print("a) Z1, Z2 =", round(Z1, 4), round(Z2, 4), "-> X =", round(50 + 8 * Z1, 4), round(50 + 8 * Z2, 4))
P, k, thr = 1.0, 0, math.exp(-1.5)
for u in U[2:]:
    P *= u
    print("   U =", u, "product =", round(P, 5), "(< %.4f?)" % thr, P < thr)
    if P < thr: break
    k += 1
print("b) Poisson N =", k)
print("c) Weibull: X = alpha*(-ln(1-U))**(1/beta);  Erlang-k: X = -(1/lambda)*ln(U1*...*Uk)")

# ---------------- Q4: Nagel-Schreckenberg step ----------------
print("\n=== Q4 ===")
L, vmax = 12, 4
pos, vel = [1, 5, 9], [3, 2, 4]
gap = [(pos[(i + 1) % 3] - pos[i] - 1) % L for i in range(3)]
acc = [min(v + 1, vmax) for v in vel]
brk = [min(v, g) for v, g in zip(acc, gap)]
rnd = [max(v - 1, 0) if i == 1 else v for i, v in enumerate(brk)]   # only car 2 dawdles
new = [(p + v) % L for p, v in zip(pos, rnd)]
print("gaps", gap, "| accel", acc, "| brake", brk, "| random", rnd, "| new cells", new)

# ---------------- Q5: batch means CI ----------------
print("\n=== Q5 ===")
B = [3.1, 2.7, 3.4, 2.9, 3.6, 2.8, 3.2, 3.1]
m, s = st.mean(B), st.stdev(B)
h = 2.365 * s / math.sqrt(len(B))
print("mean =", round(m, 4), "s =", round(s, 4), "half-width =", round(h, 4),
      "CI = (%.3f, %.3f)" % (m - h, m + h))
