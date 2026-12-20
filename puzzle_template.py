def main():
  # code goes here
  with open("example.txt", "r", encoding="utf-8") as file:
    content = file.read()

  ans = 'hi advent of code'
  print('answer is:', ans)

if __name__ == "__main__":
  main()