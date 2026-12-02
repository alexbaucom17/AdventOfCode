
import sys
sys.path.append('.')
import aoc
from aoc_utils import parsing
from collections import Counter

data_rows = aoc.get_input(day=2, sample=False, index=0).splitlines()

def mapping():
  letters = 'roygbv'
  mapping = {}
  for i, c in enumerate(letters):
    for j, d in enumerate(letters):
      if i == j:
        dst = 6
      elif j < i:
        dst = 6 + j - i
      else:
        dst = abs(j - i)
      mapping[c+d] = dst
  return mapping

m = mapping()

def dist(a, b):
  return m[a+b]

def part1():
  cur = 'r'
  d = 0
  steps = [c for c in data_rows[0]]
  for step in steps:
    d += dist(cur, step)
    # print(f"cur={cur} next={next}, dist={dist}")
    cur = step
  print(d)

part1()

def part2():
  letter_counts = Counter(data_rows[0])
  seq = []
  d = 0
  print(letter_counts)
  cur = 'r'
  while letter_counts:
    max_k = 'q'
    max_v = 0
    for k in letter_counts:
      if dist(cur, k) > max_v:
        max_v = dist(cur, k)
        max_k = k
    
    d += max_v
    seq.append((max_k, letter_counts[max_k]))
    d += 6 * (letter_counts[max_k]-1)
    del letter_counts[max_k]
    cur = max_k
  print(seq)
  print(d)
  

part2()

