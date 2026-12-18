def main():
  counter = {}
  with open("2026/day1/input.txt", "r", encoding="utf-8") as f:
    for line in f:
      ID = int(line.strip())
      counter[ID] = counter.get(ID, 0) + 1
  
  k, ans = 3, 1
  top_k = sorted(counter.items(), key=lambda x: x[1], reverse=True)[:k]
  for i, _ in top_k: ans *= i
  print('answer is:', ans)
      
  
if __name__ == "__main__":
  main()