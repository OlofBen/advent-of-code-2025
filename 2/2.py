import math

def is_id(i : int): 
  s = str(i)
  for j in range(1, len(s) // 2 + 1): 
    head = s[:j]
    tail = s[j:]
    splits = tail.split(head)
    if (len(splits) == 0): continue
    if all(split == '' for split in splits): # Split removes the separator
      return True
  return False

data = open("input", "r").read().split(",")
res = 0
for item in data: 
  first, second = item.split('-')
  first = int(first)
  second = int(second)

  # lets just brute force this 
  for i in range(first, second + 1): 
    if is_id(i): 
      res += i
print(res)
      