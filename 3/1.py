

def jolt( line : str ): 
  first = 0
  second = 0
  for l in line.strip():
    i = int(l)
    if i >= first: 
      if second >= first: 
        first = second
      second = i # first must be larger then second 
    elif i > second: 
      second = i
    elif second > first: 
      first = second
      second = i

  return first * 10 + second

         
  

data = open("input", "r").readlines()

res = [jolt(l) for l in data]

print(res) 
print(sum(res))

  