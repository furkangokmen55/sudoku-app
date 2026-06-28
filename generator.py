import random
import copy

def is_valid(grid, row, col, num):
    if num in grid[row]:
        return False
    if num in [grid[i][col] for i in range(9)]:
        return False
    sr, sc = 3 * (row // 3), 3 * (col // 3)
    for i in range(sr, sr + 3):
        for j in range(sc, sc + 3):
            if grid[i][j] == num:
                return False
    return True

def create_full_grid():
    """Backtracking ile rastgele dolu bir sudoku oluşturur."""
    grid = [[0] * 9 for _ in range(9)]

    def fill(grid):
        for r in range(9):
            for c in range(9):
                if grid[r][c] == 0:
                    nums = list(range(1, 10))
                    random.shuffle(nums)
                    for n in nums:
                        if is_valid(grid, r, c, n):
                            grid[r][c] = n
                            if fill(grid):
                                return True
                            grid[r][c] = 0
                    return False
        return True

    fill(grid)
    return grid

def count_solutions(grid, limit=2):
    """Çözüm sayısını sayar, limit'e ulaşınca durur (hız için)."""
    count = [0]

    def solve(g):
        if count[0] >= limit:
            return
        for r in range(9):
            for c in range(9):
                if g[r][c] == 0:
                    for n in range(1, 10):
                        if is_valid(g, r, c, n):
                            g[r][c] = n
                            solve(g)
                            g[r][c] = 0
                    return
        count[0] += 1

    solve([row[:] for row in grid])
    return count[0]

def create_puzzle(difficulty='easy'):
    """
    Belirtilen zorlukta tek çözümlü bir sudoku bulmacası üretir.
    
    Döndürür:
        str: 81 karakterlik string, boşluklar 0
    """
    removals = {'easy': 36, 'medium': 46, 'hard': 52, 'expert': 58}
    target = removals.get(difficulty, 36)

    full = create_full_grid()
    puzzle = [row[:] for row in full]

    # Hücreleri rastgele sırayla sil, tek çözüm kontrolü yap
    positions = list(range(81))
    random.shuffle(positions)

    removed = 0
    for pos in positions:
        if removed >= target:
            break
        r, c = pos // 9, pos % 9
        backup = puzzle[r][c]
        puzzle[r][c] = 0
        if count_solutions(puzzle) == 1:
            removed += 1
        else:
            puzzle[r][c] = backup

    return ''.join(str(puzzle[r][c]) for r in range(9) for c in range(9))
