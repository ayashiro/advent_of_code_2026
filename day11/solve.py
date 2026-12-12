import re, sys
POS = re.compile(r"^acc = acc \+ (-?\d+)( if acc ([<>]) (-?\d+))?$")
NEG = re.compile(r"^acc = (-?\d+) - acc( if acc ([<>]) (-?\d+))?$")
class Logistic:
  def __init__(self, line):
    p = POS.match(line)
    n = NEG.match(line)
    assert  (p is None) != (n is None)
    if p:
      self.sign = 1
      now = p
    else:
      self.sign = -1
      now = n
    groups = now.groups()
    self.diff = int(groups[0])
    if groups[1]:
      self.cond = True
      if groups[2] == ">" :
        self.compsgn = 1
      else:
        self.compsgn = -1
      self.comp = int(groups[3])
    else:
      self.cond = False
  # return the
  def nxt(self, acc):
    if not self.cond:
      return acc * self.sign + self.diff
    if acc * self.compsgn >  self.comp * self.compsgn:
      return acc * self.sign + self.diff
    else:
      return acc
  def prev(self, start, end):
    assert start < end
    prev_start = (start - self.diff) * self.sign
    prev_end = (end - self.diff) * self.sign
    if not self.cond:
      if self.sign > 0 :
        return [(prev_start, prev_end)]
      else:
        return [(prev_end + 1, prev_start + 1)]
    if self.sign < 0 :
      prev_start, prev_end = prev_end + 1, prev_start + 1
    assert prev_start < prev_end
    ans = []
    if self.compsgn > 0 :
      if prev_start > self.comp:
        ans.append((prev_start, prev_end))
      if prev_end > self.comp + 1 and self.comp >= prev_start:
        ans.append((self.comp + 1, prev_end))
      h = min(end, self.comp + 1)
      if start  < h :
        ans.append((start, h))

      return ans
    if self.compsgn < 0 :
      if prev_end <= self.comp:
        ans.append((prev_start, prev_end))
      if prev_end > self.comp and self.comp > prev_start:
        ans.append((prev_start, self.comp))
      l = max(start, self.comp)
      if end > l:
        ans.append((l, end))
    return ans
def merge(l: list[tuple[int, int]]):
  l.sort()
  if not l : return []
  ans = []
  ps, pe = l[0]
  for x, y in l:
    if pe < x :
      ans.append((ps, pe))
      ps, pe = x, y
    pe = max(y , pe)
  ans.append((ps, pe))
  return ans
L = []
ls = []
with open(sys.argv[1]) as f :
  for line in f.readlines():
    line = line.strip()
    L.append(Logistic(line))
    ls.append(line)
acc = 2026
for l, line in zip(L, ls) :
  nxt = l.nxt(acc)
  acc = nxt
now = [(2026, 2027)]
for l, line in list(zip(L, ls))[::-1]:
  nxt = []
  for a, b in now:
    nxt += l.prev(a,b)

  q = merge(nxt)
  now = q

ans2 = 0
for a, b in now:
  ans2 += b - a
print(acc)
print(ans2)

