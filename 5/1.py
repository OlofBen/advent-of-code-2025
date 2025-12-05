r, d = open("input", "r").read().split("\n\n")

def build_range(s : str): 
  a, b = s.strip().split("-")
  return range(int(a), int(b) + 1)
  
ranges = [build_range(row) for row in r.split('\n')]

def is_in_ranges(i : int, ranges : list): 
  return any(i in r for r in ranges)

fresh = [is_in_ranges(int(i), ranges) for i in d.strip().split("\n")]
print(sum(fresh))