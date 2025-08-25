# Program to print a simple grid using lists

# Define grid using a 2D list
grid = [
    ["-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-"],
    ["-", "-", "-", "-", "-"]
]

# Print the grid
for row in grid:
    print(" ".join(row))
