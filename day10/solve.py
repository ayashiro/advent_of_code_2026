import sys


def count(x):
  table = [list(v) for v in x.split()]
  H = len(table)
  W = len(table[0])
  starts = []
  visited = set()
  ans = 0
  from collections import deque
  qu = deque()
  for i in range(H):
    for j in range(W):
      if table[i][j] == "@":
        qu.append((i,j, 0))
  while qu:
    x, y , depth = qu.popleft()
    if (x,y) in visited:
      continue
    visited.add((x, y))
    if table[x][y] == "S":
      ans += depth
      continue
    for dx, dy in zip([1,0,-1,0], [0,1,0,-1]):
      nx, ny = x + dx , y + dy
      if table[nx][ny] == "#" or (nx,ny) in visited:
        continue
      qu.append((nx, ny , depth + 1))
  return ans


def gold(x):
  table = [list(v) for v in x.split()]
  nearlest_goal = {}

  H = len(table)
  W = len(table[0])
  starts = []
  ends = []
  visited = set()
  ans = 0
  from collections import deque
  import heapq
  qu = deque()
  for i in range(H):
    for j in range(W):
      if table[i][j] == "@":
        starts.append((i,j))
      if table[i][j] == "S":
        qu.append((i,j, 0))
  while qu:
    x, y , d  = qu.popleft()
    if (x,y) in nearlest_goal:
      continue
    nearlest_goal[(x,y)] = d
    for dx, dy in zip([1,0,-1,0],[0,1,0,-1]):
      nx, ny = x + dx, y + dy
      if table[nx][ny] == "#" or (nx,ny) in nearlest_goal:
        continue
      qu.append((nx, ny, d + 1))
  hq  = [(0,0, 0, tuple(starts))]

  while hq:
    _, _,depth, locations = heapq.heappop(hq)
    if locations in visited:
      continue
    if all(table[x][y] == "S"  for x, y in locations):
      return depth
    visited.add(locations)
    for dx, dy in zip([1,0,-1,0],[0,1,0,-1]):
      locs = []
      for x, y in locations:
        nx,ny = x + dx , y + dy
        if table[nx][ny] == "#" :
          nx,ny = x, y
        locs.append((nx,ny))
      t = tuple(locs)
      if t not in visited :

        ng = max(nearlest_goal[(a,b)] for a,b in t )
        heapq.heappush(hq,(ng + depth + 1, ng,depth + 1,t))

  return None

with open(sys.argv[1]) as f :
  ans = 1
  ans2 = 1
  x = f.read().strip().split("\n\n")
  for i, v in enumerate(x):
    ans *= count(v)
    tmp = gold(v)
    ans2 *= tmp
print(ans)
print(ans2)



