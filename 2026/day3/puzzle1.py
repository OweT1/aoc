def main():
  row_map, col_map = {}, {}
  grid = []
  with open("2026/day3/input.txt", "r", encoding="utf-8") as file:
    row = 0
    for line in file:
      for col, c in enumerate(line):
        if c == '#':
          if row not in row_map:
            row_map[row] = []
          row_map[row].append(col)
          
          if col not in col_map:
            col_map[col] = []
          col_map[col].append(row)
      row += 1
      grid.append(line.strip())
  
  ans = 0
  for row, line in enumerate(grid):
    for col, c in enumerate(line):
      if row not in row_map or col not in col_map or grid[row][col] != '#': continue
      
      row_eles = row_map[row]
      col_eles = col_map[col]

      for c in row_eles:
        for r in col_eles:
          if row > r and col > c and grid[r][c] == '#' and row - r == col - c:
            ans += 1

  print('answer is:', ans)

if __name__ == "__main__":
  main()