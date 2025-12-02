
data = open("input", "r").readlines()
dile = 50
sum = 0

for line in data: 
  sign = 1
  if (line[0] == 'R'): 
    sign = -1 
    
  num = int(line[1:])
  sum += num // 100 # rotations during the movement
  mod_steps = (abs(num) % 100) * sign
  # are they in the same hundreds
  if ((dile + mod_steps >= 100 or dile + mod_steps <= 0) and dile != 0): sum += 1 # are we landing on the correct 
  dile += mod_steps 
  dile %= 100
    
print(sum)
