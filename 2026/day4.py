
import sys
sys.path.append('.')
import aoc
from aoc_utils import parsing
import numpy as np
from itertools import product

data_rows = aoc.get_input(day=4, sample=False, index=1).splitlines()
color_ix = {c: i for i, c in enumerate("roygbv")}
color_ix['?'] = -1

def match(code_np, mask_np, test_np, n_tiles):
  test_np = np.tile(test_np, int(n_tiles))
  match = code_np == test_np[:len(code_np)]
  return np.all(match[mask_np])


def solve_min_inst(row):
  print(row)
  code_np = np.array([color_ix[c] for c in row])
  mask_np = code_np != -1
  if not np.any(mask_np):
    return 1

  uniques = np.unique(code_np[mask_np])
  n_uniques = len(uniques)

  for i in range(n_uniques, len(code_np)+1):
    print(f"trying length {i} with uniques {uniques}")
    n_tiles = np.ceil(len(code_np) / i)

    # TODO: Vectorize this loop
    for c in product(uniques, repeat=i):
      if match(code_np, mask_np, c, n_tiles):
        print(f"found match with length {i}: {c}")
        # print("---------")
        return i
  
  raise Exception("no match")


def solve_min_inst_v2(row):
  # print(row)
  code_np = np.array([color_ix[c] for c in row])
  mask_np = code_np != -1
  if not np.any(mask_np):
    return 1
  uniques = np.unique(code_np[mask_np])
  n_uniques = len(uniques)
  for chunk_size in range(n_uniques, len(code_np)+1):
    print(f"trying length {chunk_size}")
    pad = chunk_size - (len(code_np) % chunk_size)
    padded_code = np.pad(code_np, (0, pad), constant_values=-1)
    stacked = padded_code.reshape(-1, chunk_size)
    # print(stacked)
    valid = True
    for j in range(chunk_size):
      col_uniques = set(np.unique(stacked[:, j]))
      col_uniques.discard(-1)
      if len(col_uniques) > 1:
        valid = False
        break
    if valid:
      # print(f"found match with length {chunk_size}")
      return chunk_size

  raise Exception("no match")



def part1():
  num_inst = 0
  for row in data_rows:
    num_inst += solve_min_inst_v2(row)
  print(f"num_inst: {num_inst}")

# part1()

def part2():
  mega_row = "".join(data_rows)
  print(solve_min_inst_v2(mega_row))

part2()

