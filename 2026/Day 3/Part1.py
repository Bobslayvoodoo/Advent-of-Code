tree_locations = {}

with open("Input.txt") as file:
    for y,line in enumerate(file):
        for x,tile in enumerate(line.strip()):
            if tile == "#":
                tree_locations[(x,y)] = 1
    max_square_size = min(x,y)
    max_x = x
    max_y = y
                
square_count = 0
for start_x,start_y in tree_locations.keys():
    too_big = False
    for square_size in range(1,max_square_size+1):
        corners = [(start_x+square_size,start_y+square_size),(start_x,start_y+square_size),(start_x+square_size,start_y)]
        for corner in corners:
            if max_x < corner[0] or max_y < corner[1]:
                too_big = True
                break
            if corner not in tree_locations:
                break
        else:
            square_count += 1
        if too_big == True:
            break
        
print(square_count)