r, d = open("input", "r").read().split("\n\n")

def build_range(s : str): 
  a, b = s.strip().split("-")
  return int(a), int(b)

def is_overlapp(r1, r2): 
  return(r1[0] <= r2[1] and r1[1] >= r2[0]) or (r2[0] <= r1[1] and r2[1] >= r1[0])


def union(r1, r2): 
  return(min(r1[0], r2[0]), max(r1[1], r2[1]))
  
  
ranges = [build_range(row) for row in r.split('\n')]

for i in range(len(ranges)): 
  head = ranges.pop(0)
  merged = False
  for j in range(len(ranges)): 
    if (is_overlapp(head, ranges[j])): 
      ranges[j] = union(head, ranges[j])
      merged = True
      break
  if not merged: 
    ranges.append(head)
    
print(ranges)
lengths = [b - a + 1 for a, b in ranges]
print(lengths)
print(sum(lengths))