square_size = 11
adjs = ((1,0),(0,1),(-1,0),(0,-1))

grid = [["#" for _ in range(square_size)] for _ in range(square_size)]

def print_grid(g):
    for line in g:
        print("".join(line))
        
        

def chomp_grid(old_grid):
    new_grid = [["." for _ in range(square_size)] for _ in range(square_size)]
    for y,row in enumerate(grid):
        for x,char in enumerate(row):
            if char == ".":
                continue
            connections = 0
            for adjacent in adjs:
                new_x = x + adjacent[0]
                new_y = y + adjacent[1]
                if 0 <= new_x < square_size and 0 <= new_y < square_size:
                    if grid[new_x][new_y] == "#":
                        connections += 1
            if connections > 2:
                new_grid[y][x] = "#"
                
    return new_grid

while True:
    print_grid(grid)
    grid = chomp_grid(grid)
    input()
