data = open("input", "r").readlines()
data = [list(d.strip()) for d in data]

PAPER = '@'

def num_neighbours(M, x : int, y : int, x_max, y_max): 
  sum = 0
  for i in range(-1, 2):
    for j in range(-1, 2):
      # print(i, j)
      pos_x = x + i
      pos_y = y + j
      if (pos_x < 0 or pos_y < 0 or pos_x >= x_max or pos_y >= y_max): 
        continue # outside 
      if (pos_x == x and pos_y == y): 
        continue # same pos 
      if M[pos_x][pos_y] == PAPER: 
        sum += 1
  return sum
   
   
len_x = len(data)
len_y = len(data[0])

s = 0
last_sum = -1
while last_sum != s: 
  last_sum = s
  for p_x in range(len_x): 
    for p_y in range(len_y): 
      if data[p_x][p_y] == PAPER and num_neighbours(data, p_x, p_y, len_x, len_y) < 4: 
        s += 1
        data[p_x][p_y] = 'x'
      
print(s)