
import sys
sys.path.append('.')
import aoc
from aoc_utils import parsing
import dataclasses
import enum
import copy
import random

data_rows = aoc.get_input(day=5, sample=False, index=0).splitlines()

@enum.unique
class OpCode(enum.Enum):
  APP = 'APP'
  MUL = 'MUL'
  DIV = 'DIV'
  REP = 'REP'
  OCT = 'OCT'
  BCK = 'BCK'

@dataclasses.dataclass(frozen=True)
class Op:
  op: OpCode
  a: int | None = None
  b: int | None = None

  def __repr__(self):
    s = f'{self.op}'
    if self.a is not None:
      s += f' {self.a}'
    if self.b is not None:
      s += f'->{self.b}'
    return s

  def apply(self, x: int) -> int:
    if self.op == OpCode.APP:
      assert self.a is not None
      if x == 0:
        return self.a
      else:
        return x * 10 + self.a
    elif self.op == OpCode.MUL:
      assert self.a is not None
      return x * self.a
    elif self.op == OpCode.DIV:
      assert self.a is not None
      return x // self.a
    elif self.op == OpCode.REP:
      assert self.a is not None and self.b is not None
      return int(str(x).replace(str(self.a), str(self.b)))
    elif self.op == OpCode.OCT:
      return int(oct(x)[2:])  # Remove the '0o' prefix
    elif self.op == OpCode.BCK:
      return int(str(x)[:-1]) if x >= 10 else 0
    else:
      raise ValueError(f"Unknown operation: {self.op}")

def parse_op(s: str) -> Op:
  s = s.strip()[1:-1]  # Remove surrounding brackets
  if s == 'oct':
    return Op(OpCode.OCT)
  elif s == 'bksp':
    return Op(OpCode.BCK)
  elif s.startswith('*'):
    return Op(OpCode.MUL, int(s[1:]))
  elif s.startswith('/'):
    return Op(OpCode.DIV, int(s[1:]))
  elif '->' in s:
    parts = s.split('->')
    return Op(OpCode.REP, int(parts[0]), int(parts[1]))
  else:
    return Op(OpCode.APP, int(s))

def find_reachable_nums(ops: list[Op], current_ops: tuple[Op, ...], current_val: int, mem: dict[int, tuple[Op, ...]], maxdepth: int):
  if maxdepth == 0:
    return 
  for op in ops:
    new_val = op.apply(current_val)
    if new_val in mem and len(mem[new_val]) <= (len(current_ops) + 1):
      continue
    new_ops = tuple(list(copy.deepcopy(current_ops)) + [op])
    mem[new_val] = new_ops
    find_reachable_nums(ops, new_ops, new_val, mem, maxdepth-1)


def find_reachable_nums_2(ops: list[Op], current_ops: tuple[Op, ...], current_val: int, mem: dict[int, tuple[Op, ...]], maxdepth: int):
  if maxdepth == 0:
    return 
  for op in ops:
    new_val = op.apply(current_val)
    if new_val > 9999:
      continue
    if new_val in mem and len(mem[new_val]) <= (len(current_ops) + 1):
      continue
    new_ops = tuple(list(copy.deepcopy(current_ops)) + [op])
    mem[new_val] = new_ops
    find_reachable_nums_2(ops, new_ops, new_val, mem, maxdepth-1)



def print_summary(mem: dict[int, tuple[Op, ...]]):
  val_sum = 0
  for val, ops in dict(sorted(mem.items(), key=lambda item: item[0])).items():
    # print(f"{val}: {ops}")
    val_sum += val
  print(f'Total: {val_sum}')

def part1():
  ops = data_rows[0].split(' ')
  parsed_ops = [parse_op(op) for op in ops]
  print(parsed_ops)
  random.shuffle(parsed_ops)
  print(parsed_ops)

  mem = {}
  start = 0
  current_ops = tuple()
  find_reachable_nums(parsed_ops, current_ops, start, mem, maxdepth=3)

  print_summary(mem)
    
# part1()

def part2():
  ops = data_rows[0].split(' ')
  parsed_ops = [parse_op(op) for op in ops]
  print(parsed_ops)
  random.shuffle(parsed_ops)
  print(parsed_ops)

  mem = {}
  start = 0
  current_ops = tuple()
  find_reachable_nums_2(parsed_ops, current_ops, start, mem, maxdepth=30)

  print_summary(mem)

part2()

