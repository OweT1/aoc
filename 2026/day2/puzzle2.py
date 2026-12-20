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
  
  char_mapping = {}
  for c in path:
    char_mapping[c] = char_mapping.get(c, 0) + 1
  
  ans = char_mapping.get('r', 0) * items
  curr = 'r'
  for c, _ in sorted({k: v for k, v in pos_mapping.items() if k != 'r'}.items(), key=lambda x: x[1], reverse=True):
    if c == 'r': continue # we already process 'r' at the start
    amt = char_mapping.get(c, 0)
    if amt > 0:
      ans += diff_mapping[(curr, c)] + (amt - 1) * items
      curr = c

  print('answer is:', ans)

if __name__ == "__main__":
  main()