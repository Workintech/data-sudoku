# pylint: disable=missing-docstring

def sudoku_validator(grid):
    # 1. Her Satırı Kontrol Et
    for row in grid:
        if sorted(row) != list(range(1, 10)):
            return False

    # 2. Her Sütunu Kontrol Et
    for col_index in range(9):
        column = [grid[row_index][col_index] for row_index in range(9)]
        if sorted(column) != list(range(1, 10)):
            return False

    # 3. Her 3x3 Bloğu Kontrol Et
    # r (row) ve c (column) başlangıç noktaları: 0, 3, 6
    for r in range(0, 9, 3):
        for c in range(0, 9, 3):
            block = []
            # Başlangıç noktasından itibaren 3x3'lük alanı tara
            for i in range(3):
                for j in range(3):
                    block.append(grid[r + i][c + j])

            if sorted(block) != list(range(1, 10)):
                return False

    return True
