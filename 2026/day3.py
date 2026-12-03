
import sys
sys.path.append('.')
import aoc
import numpy as np
from aoc_utils import parsing
from aoc_utils import grid

data_rows = aoc.get_input(day=3, sample=False, index=0).splitlines()
g = grid.grid_from_str(data_rows)
# print(g)

def part1():
  r, c = np.nonzero(g.numpy())
  unique_rows, row_mask, row_counts = np.unique(r, return_inverse=True, return_counts=True)
  # print(unique_rows)
  # print(row_mask)
  # print(row_counts)
  sqr_count = 0

  for mask_ix, z in enumerate(zip(unique_rows, row_counts)):
    r_id, count = z
    if count <= 1:
      continue

    col_vals = c[row_mask==mask_ix]

    for j in range(count-1):
      for k in range(j+1, count):
        p1 = grid.Coord(int(r_id), int(col_vals[j]))
        p2 = grid.Coord(int(r_id), int(col_vals[k]))
        # print(p1, p2)
        delta = p2.col - p1.col
        # print(delta)
        p3 = grid.Coord(int(r_id)+delta, int(col_vals[j]))
        p4 = grid.Coord(int(r_id)+delta, int(col_vals[j]+delta))
        if g.safe_get(p3, invalid=0) and g.safe_get(p4, invalid=0):
          # print("found sqr")
          sqr_count += 1

  print(f'final count: {sqr_count}')

# part1()

def part2():
  sqrs = set()
  r, c = np.nonzero(g.numpy())
  # print(r)
  # print(c)
  nz_pts = list([np.array([r[i], c[i]]) for i in range(len(r))])
  # print(nz_pts)
  nz_set = set(map(tuple, nz_pts))
  for i in range(len(nz_pts) - 1):
    for j in range(i+1, len(nz_pts)):
      for s in [1, -1]:
        p1 = nz_pts[i]
        p2 = nz_pts[j]
        d = p2 - p1
        dT = np.array([d[1], d[0]])
        dT *= np.array([1, s])
        p3 = p1 + dT
        p4 = p2 + dT
        diag1 = p4 - p1
        diag2 = p3 - p2
        if np.linalg.norm(diag1) != np.linalg.norm(diag2):
          # print(f'bad normm: {p1}, {p2}, {p3}, {p4}')
          continue

        if tuple(p3) in nz_set and tuple(p4) in nz_set:
          id = tuple(sorted([tuple(p1), tuple(p2), tuple(p3), tuple(p4)]))
          # print(id)
          # if id not in sqrs:
            # print(f"found: {p1}, {p2}, {p3}, {p4}")
            # print('dup')
          sqrs.add(id)
          break

  print(f'final count: {len(sqrs)}')
      

part2()

