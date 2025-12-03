from tqdm import tqdm



def jolt( line : str, switches, jolt_map): 
  res = jolt_map.get((line, switches))
  if res != None: 
    return res
  
  if switches == 0: 
    return 0
  if len(line) < switches: 
    return 0
  
  head = int(line[0])
  
  res = max(
    jolt(line[1:], switches, jolt_map), # We are not using the number
    (head * 10**(switches - 1)) + jolt(line[1:], switches - 1, jolt_map)
    )
  jolt_map[(line, switches)] = res
  return res
  

         
  

data = open("input", "r").readlines()

res = [jolt(l.strip(), 12, {}) for l in tqdm(data)]

print(res) 
print(sum(res))

  