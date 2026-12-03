import math

def display_square(start,corners):
    max_x = 0
    max_y = 0
    for corner in corners:
        if corner[0] > max_x:
            max_x = corner[0]
        if corner[1] > max_y:
            max_y = corner[1]
            
    grid = [["." for _ in range(max_x+1)] for _ in range(max_y+1)]
    grid[start[1]][start[0]] = "#"
    for corner in corners:
        grid[corner[1]][corner[0]] = "#"
        
    print()
    for line in grid:
        print("".join(line))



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
for pointer,start_coords in enumerate(tree_locations.keys()):
    start_x,start_y = start_coords
    #print("start:")
    #print(start_coords)
    for end_coords in list(tree_locations.keys())[pointer+1:]:
        #print()
        #print(end_coords)
        end_x,end_y = end_coords
        opposite = end_y - start_y
        adjacent = end_x - start_x
        if adjacent <= 0:
            continue
        angle_radians = math.atan(opposite/adjacent) - math.radians(45)
        distance = (opposite**2 + adjacent**2)**0.5
        square_size = ((distance**2)/2)**0.5
        #print(math.degrees(angle_radians))
        #print(square_size)
        # find corners:
        corners = []
        x1 = square_size * math.cos(angle_radians)
        y1 = (square_size*math.sin(angle_radians))
        if round(x1,5).is_integer() and round(y1,5).is_integer():
            x1 = int(round(x1)) + start_x
            y1 = int(round(y1)) + start_y
            corners.append((x1,y1))
        else:
            continue
        
        x2 = -(square_size*math.sin(angle_radians))
        y2 = square_size * math.cos(angle_radians)
        if round(x2,5).is_integer() and round(y2,5).is_integer():
            x2 = int(round(x2)) + start_x
            y2 = int(round(y2)) + start_y
            corners.append((x2,y2))
        else:
            continue
        #print(corners)
        for corner in corners:
            if corner not in tree_locations:
                break
        else:
            square_count += 1
        
print(square_count)
        