def load_grid(filepath):
    with open(filepath, "r") as f:
        lines = f.read().strip().split("\n")
    grid = [list(line.strip()) for line in lines if line.strip()]
    return grid

# PART 1 
def count_word(grid, word):
    n_rows, n_cols = len(grid), len(grid[0])
    word_len = len(word)
    count = 0

    def check(x, y, dx, dy):
        for i in range(word_len):
            nx, ny = x + dx*i, y + dy*i
            if not (0 <= nx < n_rows and 0 <= ny < n_cols):
                return False
            if grid[nx][ny] != word[i]:
                return False
        return True

    for x in range(n_rows):
        for y in range(n_cols):
            for dx, dy in DIRECTIONS:
                if check(x, y, dx, dy):
                    count += 1

    return count

# PART 2
def count_xmas(grid):
    n_rows, n_cols = len(grid), len(grid[0])
    word1 = "MAS"
    word2 = word1[::-1]  # SAM
    count = 0

    for i in range(1, n_rows-1):
        for j in range(1, n_cols-1):
            diag1 = grid[i-1][j-1] + grid[i][j] + grid[i+1][j+1]
            diag2 = grid[i-1][j+1] + grid[i][j] + grid[i+1][j-1]
            if (diag1 in [word1, word2]) and (diag2 in [word1, word2]):
                count += 1
    return count

grid = load_grid("input.txt") 
word = "XMAS"
DIRECTIONS= [(0,1), (0,-1), (1,0), (-1,0), (1,1), (-1,-1), (-1,1), (1,-1)]
print("Total word occurrences:", count_word(grid, word))
print("Total X-MAS occurrences:", count_xmas(grid))