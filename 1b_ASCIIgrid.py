# Program to read ASCII grid, find Start 'S' and Task cells 'T'

grid = [
    ['-', '-', 'S', '-', '-'],
    ['-', 'T', '-', '-', '-'],
    ['-', '-', '-', 'T', '-'],
    ['-', '-', '-', '-', '-'],
    ['T', '-', '-', '-', '-']
]

start = None
tasks = []

for i in range(len(grid)):
    for j in range(len(grid[i])):
        if grid[i][j] == 'S':
            start = (i, j)
        elif grid[i][j] == 'T':
            tasks.append((i, j))

print("Start Position (S):", start)
print("Task Cells (T):", tasks)
