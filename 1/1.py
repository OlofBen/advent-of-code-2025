
data = open("input", "r").readlines()
dile = 50
sum = 0

for line in data: 
  sign = 1
  if (line[0] == 'R'): 
    sign = -1 
    
  dile += sign * int(line[1:])
  if dile % 100 == 0: 
    sum += 1 
    
print(sum)
