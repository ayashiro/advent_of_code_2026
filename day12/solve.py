import re, sys

PAT = re.compile(r"^Room \"(.+)\":$")
norm = {}
rec = {}
delta = list(zip([1, 0, -1, 0], [0, 1, 0, -1]))


def connections(table):
  from collections import deque
  N = len(table)
  assert N % 2 == 1
  assert all(len(x) == N for x in table)
  mid = N // 2
  cords = [(0, mid), (mid, 0), (N - 1, mid), (mid, N - 1)]
  dists = {}
  for ind, (sx, sy) in enumerate(cords):
    visited = {}
    qu = deque()
    qu.append((sx, sy, 0))
    while qu:
      x, y, d = qu.popleft()
      if (x, y) in visited:
        continue
      visited[(x, y)] = d
      for dx, dy in delta:
        nx, ny = x + dx, y + dy
        if nx < 0 or ny < 0 or nx >= N or ny >= N:
          continue
        if (nx, ny) not in visited and table[nx][ny] != "#":
          qu.append((nx, ny, d + 1))
    for v in range(4):
      if v == ind:
        continue
      if cords[v] not in visited:
        continue
      dists[(ind, v)] = visited[cords[v]]

  for v in range(4):
    if (1, v) in dists:
      dists[("L", v)] = dists[(1, v)]
    if (v, 3) in dists:
      dists[(v, "R")] = dists[(v, 3)]
  if (1, 3) in dists:
    dists[("L", "R")] = dists[(1, 3)]
  return dists


def recursions(table, prev_map):
  N = len(table)
  assert N % 2 == 1
  assert all(len(x) == N for x in table)
  mid = N // 2
  cords = [(0, mid, 0), (mid, 0, 1), (N - 1, mid, 2), (mid, N - 1, 3)]
  c_map = {(x, y): v for x, y, v in cords}
  starts = [
      (0, [(0, 0, mid, 0)]),
      (1, [(0, mid, 0, 1)]),
      (2, [(0, N - 1, mid, 2)]),
      (3, [(0, mid, N - 1, 3)]),
      ("L", [(0, x, 0, "L") for x in range(N)]),
  ]
  ans = {}
  import heapq
  for ind, init_qu in starts:
    visited = {}
    qu = list(init_qu)
    heapq.heapify(qu)
    while qu:
      depth, x, y, direction = heapq.heappop(qu)
      if (x, y, direction) in visited:
        continue
      visited[(x, y, direction)] = depth
      for dd, (dx, dy) in enumerate(delta):
        nx, ny = x + dx, y + dy
        if nx < 0 or ny < 0 or nx >= N or ny >= N:
          continue
        if direction != "L" and abs(dd - direction) == 2:
          # cannot back to the previous direction
          continue
        if (nx, ny, dd) in visited:
          continue
        patch = (direction, (dd + 2) % 4)
        if patch not in prev_map[table[x][y]]:
          continue
        w = prev_map[table[x][y]][patch]
        heapq.heappush(qu, (depth + w + 1, nx, ny, dd))

    for (x, y, dd), v in visited.items():
      if (x, y) in c_map:
        n_ind = c_map[(x, y)]
        if n_ind != ind:
          patch = (dd, n_ind)
          if patch in prev_map[table[x][y]]:
            total = v + prev_map[table[x][y]][patch]
            if (ind, n_ind) not in ans or total < ans[(ind, n_ind)]:
              ans[(ind, n_ind)] = total

      if y == N - 1 and ind != 3:
        patch = (dd, "R")
        if patch in prev_map[table[x][y]]:
          total = v + prev_map[table[x][y]][patch]
          if (ind, "R") not in ans or total < ans[(ind, "R")]:
            ans[(ind, "R")] = total
  return ans






with open(sys.argv[1]) as f:
  maps = f.read().strip().split("\n\n\n")
  prev_map = {}
  alphabets = set()
  for ind, r, n in [v.split("\n\n") for v in maps]:
    alphabet = PAT.match(ind).group(1)
    alphabets.add(alphabet)
    norm[alphabet] = n.split()
    rec[alphabet] = r.split()
    prev_map[alphabet] = connections(norm[alphabet])

for _ in range(9):
  current_map = {}
  for a in alphabets:
    current_map[a] = recursions(rec[a], prev_map)
  prev_map = current_map

print("T (L -> R):", current_map["T"][("L", "R")])
print("T (1 -> 3):", current_map["T"].get((1, 3)))

