import sys


delta = list(zip(*(
  (1, 0, -1, 0),
  (0, 1, 0, -1)
)))

direction = {
  '|' : (0, 2),
  '-' : (1, 3),
  'J' : (2, 3),
  'L' : (1, 2),
  'F' : (0, 1),
  '7' : (0, 3),
}
points = {k:v for k, v in zip ("|-JLF7", [2,3,13,11,5,7])}
dir_inv = {v:k for k, v in direction.items()}
inverse = lambda x: (x + 2) % 4

UNASSIGNED = 0
DETERMINED = 1
CONNECTED = 1
BLOCKED = 2

class Node():
  def __init__(self, x, y):
    self.x = x
    self.y = y
    self.edge = [UNASSIGNED] * 4
  def assign(self, s: str):
    assert s in direction
    directions = direction[s]
    for i in range(4):
      if i in directions:
        assert self.edge[i] in (UNASSIGNED , DETERMINED)
        self.edge[i] = DETERMINED
      else:
        assert self.edge[i] in (UNASSIGNED, BLOCKED)
        self.edge[i] = BLOCKED
  def connect(self, node):
    dx = node.x - self.x
    dy = node.y - self.y
    direction = delta.index((dx, dy))
    inverse_direction = inverse(direction)
    assert self.edge[direction] != BLOCKED
    assert node.edge[inverse_direction] != BLOCKED
    self.edge[direction] = CONNECTED
    node.edge[inverse_direction] = CONNECTED
  def disconnect(self, node):
    dx = node.x - self.x
    dy = node.y - self.y
    direction = delta.index((dx, dy))
    inverse_direction = inverse(direction)
    assert self.edge[direction] != CONNECTED
    assert node.edge[inverse_direction] != CONNECTED
    self.edge[direction] = BLOCKED
    node.edge[inverse_direction] = BLOCKED

  def __repr__(self):
    d = {UNASSIGNED:"UNASSIGNED", DETERMINED: "CONNECTED", BLOCKED: "BLOCKED"}
    e = [d[v] for v in self.edge]
    return f'{(self.x, self.y)}: {e}'

import sys
table = []
with open(sys.argv[1]) as f :
  for line in f.readlines():
    line = line.strip()
    table.append(list(line))
H, W = len(table), len(table[-1])
nodes = {}
visited = set()
from collections import deque
qu = deque()
for x in range(H):
  for y in range(W):
    if table[x][y] == "#":continue
    node = Node(x,y)
    nodes[(x,y)] = node
    for i, (dx, dy) in enumerate(delta):
      nx, ny = x + dx , y + dy
      if nx < 0 or nx >= H  or ny < 0 or ny >= W or table[nx][ny] == "#":
        node.edge[i] = BLOCKED
        continue
      if table[x][y] in direction:
        if i in direction[table[x][y]]:
          node.edge[i] = CONNECTED
        else:
          node.edge[i] = BLOCKED
        continue
      if table[nx][ny] == ".":
        node.edge[i] = UNASSIGNED
        continue
      if inverse(i) in direction[table[nx][ny]]:
        node.edge[i] = CONNECTED
      else:
        node.edge[i] = BLOCKED
    if node.edge.count(BLOCKED) == 2:
      for i in range(4):
        if node.edge[i] != BLOCKED:
          node.edge[i] = CONNECTED
      qu.append(node)

while qu:
  now = qu.popleft()
  x, y = now.x, now.y
  if (x,y) in visited:
    continue
  visited.add((x,y))
  table[x][y] = dir_inv[tuple(i for i in range(4) if now.edge[i] == CONNECTED)]
  for i, (dx, dy) in enumerate(delta):
    nx , ny = x + dx, y + dy
    if (nx, ny) not in nodes or (nx, ny) in visited:
      continue
    nxt = nodes[(nx,ny)]
    if now.edge[i] == CONNECTED:
      now.connect(nxt)
    else:
      now.disconnect(nxt)
    if nxt.edge.count(BLOCKED) == 2 :
      for i in range(4):
        if nxt.edge[i] != BLOCKED:
          nxt.edge[i] = CONNECTED
      qu.append(nxt)
    elif nxt.edge.count(CONNECTED) == 2:
      for i in range(4):
        if nxt.edge[i] != CONNECTED:
          nxt.edge[i] = BLOCKED
      qu.append(nxt)
    else:
      continue




ans = 0
for x in range(H):
  for y in range(W):
    if table[x][y] not in (".", "#"):
      ans += points[table[x][y]] * (x + 1 + y * 1000)
print(ans)


class UnionFind():
  def __init__(self, n):
    self.data = [-1] * n
  def root(self, i):
    if self.data[i] < 0:
      return i
    ans = self.root(self.data[i])
    self.data[i] = ans
    return ans
  def union(self, a,b):
    r1, r2 = self.root(a) , self.root(b)
    if r1 == r2: return
    sz1  = self.size(r1)
    self.data[r1] = r2
    self.data[r2] -= sz1
  def size(self, x):
    return -self.data[self.root(x)]

N = len(nodes)
index_map = {(x,y): i for i, (x,y) in enumerate(nodes.keys())}

from collections import defaultdict
qu = deque()
uf = UnionFind(N)
agg = defaultdict(int)
count = 0
for node in nodes.values():
  x , y = node.x, node.y
  for i, (dx, dy) in enumerate(delta):
    if node.edge[i] != CONNECTED:
      continue
    nx, ny = x + dx , y + dy
    a = index_map[(x,y)]
    b = index_map[(nx, ny)]
    uf.union(a,b)
  if table[x][y] == ".":
    u, b, c = (node.edge.count(i) for i in (UNASSIGNED, BLOCKED, CONNECTED))
    agg[(u,b,c)] += 1


def search_candidate(x, y):
    ufind = index_map[(x,y)]
    candidate = []
    for i, (dx, dy) in enumerate(delta):
      if nodes[(x,y)].edge[i] != UNASSIGNED:
        continue
      nx, ny = x + dx , y + dy
      if (nx,ny) not in nodes: continue
      if table[nx][ny] != ".": continue
      nxufind = index_map[(nx,ny)]
      if uf.root(ufind) == uf.root(nxufind):
        continue
      candidate.append((i, nx, ny))
    return candidate



for _ in range(10):
  qu = deque()
  for x in range(H):
    for y in range(W):
      if (x,y) not in nodes:continue
      if table[x][y] != ".":continue
      agg = [0] * 3
      node = nodes[(x,y)]
      for e in node.edge:
        agg[e] += 1
      candidate = search_candidate(x,y)
      if len(candidate) == 1 and agg[UNASSIGNED] == 2 and not (agg[BLOCKED] == 2 or agg[CONNECTED] == 2):
        ind, px, py = candidate[0]
        for i, (dx, dy ) in enumerate(delta):
          nx, ny = x + dx , y + dy
          if ind == i:
            assert node.edge[i] == UNASSIGNED
            node.connect(nodes[(nx,ny)])
          elif node.edge[i] == UNASSIGNED:
            node.disconnect(nodes[(nx,ny)])
        qu.append(node)

  while qu:
    now = qu.popleft()
    x, y = now.x, now.y
    if (x,y) in visited:
      continue
    visited.add((x,y))
    for line in table:
      pass
      #print("".join(line))
    table[x][y] = dir_inv[tuple(i for i in range(4) if now.edge[i] == CONNECTED)]
    for i, (dx, dy) in enumerate(delta):
      nx, ny = x + dx, y + dy
      if (nx, ny) not in nodes or table[nx][ny] != "." or (nx,ny)  in visited:
        continue
      nxt = nodes[(nx,ny)]
      if now.edge[i] == CONNECTED:
        now.connect(nxt)
        uf.union(index_map[(x,y)], index_map[(nx,ny)])
      else:
        now.disconnect(nxt)
      agg = [0]*3
      for i in nxt.edge:
        agg[i] += 1
      if agg[CONNECTED]== 2:
        for v in range(4):
          if nxt.edge[v] != CONNECTED:
            nxt.edge[v] = BLOCKED
        qu.append(nxt)
        continue
      if agg[BLOCKED] == 2:
        for v in range(4):
          if nxt.edge[v] != BLOCKED:
            nxt.edge[v] = CONNECTED
        qu.append(nxt)
        continue
      nxtagg = [0] * 3
      for v in nxt.edge:nxtagg[v] += 1
      candidate = search_candidate(nx,ny)
      if len(candidate) == 1 and agg[UNASSIGNED] == 2 and not(agg[CONNECTED] == 2 or agg[BLOCKED] == 2):
        ind, _, _ = candidate[0]
        for i, (ddx, ddy) in enumerate(delta):
          nnx, nny = nx + ddx , ny + ddy
          if i == ind:
            assert nxt.edge[i] == UNASSIGNED
            nxt.connect(nodes[(nnx, nny)])
            uf.union(index_map[(nx,ny)], index_map[(nnx, nny)])
          elif nxt.edge[i] == UNASSIGNED:
            nxt.disconnect(nodes[(nnx,nny)])
        qu.append(nxt)









ans = 0
for x in range(H):
  for y in range(W):
    if table[x][y] not in (".", "#"):
      ans += points[table[x][y]] * (x + 1 + y * 1000)
for line in table:
  print("".join(line))
print(ans)
