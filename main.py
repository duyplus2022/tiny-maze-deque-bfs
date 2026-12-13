import os
from collections import deque
f, = os.listdir('/input')
a = open('/input/' + f)
next(a)
out = open('/output/' + f[:-2] + 'out', 'w')
for line in a:
  r, b = map(int, line.split())
  b += 1
  g = ''.join(map(next, [a]*r)) + '\n' * b
  dist = [-(i in '.S') for i in g]
  start = g.find('S')
  queue = deque([g.find('E')])
  while queue and dist[start] < 0:
    i = queue.popleft()
    for j in i - 1, i + 1, i - b, i + b:
      if dist[j] < 0:
        dist[j] = dist[i] + 1
        queue.append(j)
  print(dist[start], file=out)