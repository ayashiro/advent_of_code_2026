from collections import defaultdict
from fractions import Fraction
import re
import sys
import numpy as np


value = []
from_value = []
between_value = []

value_map = {}
from_map = defaultdict(list)
rev_from_map = defaultdict(list)
between_map = defaultdict(list)
half_between_map = defaultdict(list)

AT = re.compile(r"^([A-Z]+) is at (-?\d+),(-?\d+)$")
FROM = re.compile(r"^([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)$")
BETWEEN = re.compile(r"^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$")


def parse(s: str) -> None:
  m1 = AT.match(s)
  if m1:
    val = m1.group(1)
    x = int(m1.group(2))
    y = int(m1.group(3))
    value.append((val, x, y))
    value_map[val] = (Fraction(x), Fraction(y))
    return
  m2 = FROM.match(s)
  if m2:
    val = m2.group(1)
    dx = int(m2.group(2))
    dy = int(m2.group(3))
    f = m2.group(4)
    from_value.append((val, f, dx, dy))
    from_map[val].append((f, dx, dy))
    rev_from_map[f].append((val, -dx, -dy))
    return
  m3 = BETWEEN.match(s)
  if m3:
    val = m3.group(1)
    d1 = m3.group(2)
    d2 = m3.group(3)
    between_value.append((val, d1, d2))
    between_map[val].append((d1, d2))
    half_between_map[d1].append((val, d2))
    half_between_map[d2].append((val, d1))
    return
  assert False, f"Unmatched line: {s}"


with open(sys.argv[1]) as f:
  for line in f:
    s = line.strip()
    if s:
      parse(s)


def dfs(v: str, memo=None, trace=None):
  if memo is None:
    memo = {}
  if trace is None:
    trace = set()
  if v in memo:
    return memo[v]
  if v in trace:
    return None

  trace.add(v)
  try:
    if v in value_map:
      memo[v] = value_map[v]
      return memo[v]
    for v1, v2 in between_map[v]:
      d1 = dfs(v1, memo, trace)
      if d1 is None:
        continue
      d2 = dfs(v2, memo, trace)
      if d2 is not None:
        memo[v] = ((d1[0] + d2[0]) / 2, (d1[1] + d2[1]) / 2)
        return memo[v]
    for nxt, dx, dy in from_map[v]:
      result = dfs(nxt, memo, trace)
      if result is not None:
        x, y = result
        memo[v] = (x + dx, y + dy)
        return memo[v]
    for nxt, dx, dy in rev_from_map[v]:
      result = dfs(nxt, memo, trace)
      if result is not None:
        x, y = result
        memo[v] = (x + dx, y + dy)
        return memo[v]
    for mid, left in half_between_map[v]:
      m = dfs(mid, memo, trace)
      if m is None:
        continue
      l = dfs(left, memo, trace)
      if l is not None:
        mx, my = m
        lx, ly = l
        memo[v] = (mx * 2 - lx, my * 2 - ly)
        return memo[v]
    return None
  finally:
    trace.remove(v)


shovel = dfs("SHOVEL")
print("SHOVEL: %d,%d" % (round(shovel[0]), round(shovel[1])))

# just DFS will cannot determine X as all of the variables are complicatedly entangled
print(dfs("X")) # none
names = set()
for v, _, _ in value:
  names.add(v)
for v, a, _, _ in from_value:
  names.add(v)
  names.add(a)
for s, t, u in between_value:
  names.update((s, t, u))

idx = {name: i for i, name in enumerate(sorted(names))}
num_eqs = len(value) + len(from_value) + len(between_value)
num_vars = len(names)

A = np.zeros((num_eqs, num_vars), dtype=float)
b = np.zeros((num_eqs, 2), dtype=float)

i = 0
for v, x, y in value:
  A[i, idx[v]] += 1
  b[i] = [x, y]
  i += 1
for v, a, x, y in from_value:
  A[i, idx[v]] += 1
  A[i, idx[a]] -= 1
  b[i] = [x, y]
  i += 1
for s, t, u in between_value:
  A[i, idx[s]] += 2
  A[i, idx[t]] -= 1
  A[i, idx[u]] -= 1
  b[i] = [0, 0]
  i += 1

sol, _, _, _ = np.linalg.lstsq(A, b, rcond=None)

x, y = sol[idx["X"]]
print(f"X:{round(x)},{round(y)}")
