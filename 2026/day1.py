
import sys
sys.path.append('.')
import aoc
from aoc_utils import parsing
from collections import Counter

data_rows = aoc.get_input(day=1, sample=False, index=0).splitlines()

def part1():
  counts = Counter(data_rows)
  sorted_counts = sorted([(int(k),v) for k,v in counts.items()], key=lambda x: x[1], reverse=True)
  # print(sorted_counts)
  print(sorted_counts[0][0] * sorted_counts[1][0] * sorted_counts[2][0])

part1()

def part2():
  counts = Counter(data_rows)
  sorted_counts = sorted([(int(k),v) for k,v in counts.items()], key=lambda x: x[1], reverse=False)
  # print(sorted_counts)
  print(sorted_counts[0][0] * sorted_counts[1][0] * sorted_counts[2][0])

part2()

