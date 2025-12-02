import math

def is_id(i : int): 
  length = math.ceil(math.log10(i))
  if (length % 2 != 0): 
    return False
  
  div = 10 ** (length // 2)
  return i // div == i % div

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
      