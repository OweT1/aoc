def main():
  with open("2026/day2/input.txt", "r", encoding="utf-8") as file:
    path = file.read()

  pos_mapping = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
  s_pos_mapping = sorted(pos_mapping.items(), key=lambda x: x[1])
  items = len(pos_mapping)
  diff_mapping = {}
  
  for i in range(items):
    for j in range(items):
      diff = s_pos_mapping[j][1] - s_pos_mapping[i][1]
      if diff <= 0: diff_mapping[(s_pos_mapping[i][0], s_pos_mapping[j][0])] = items + diff
      else: diff_mapping[(s_pos_mapping[i][0], s_pos_mapping[j][0])] = diff
      
  ans = 0
  curr = 'r'
  for c in path:
    ans += diff_mapping[(curr, c)]
    curr = c
  print('answer is:', ans)

if __name__ == "__main__":
  main()