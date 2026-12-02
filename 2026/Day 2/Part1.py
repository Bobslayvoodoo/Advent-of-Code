waypoints = "roygbv"

with open("Input.txt") as file:
    program = file.read().strip()
    
position = 0


for target in program:
    relative_position = position % len(waypoints)
    target_index = waypoints.index(target)
    if relative_position < target_index:
        distance = target_index - relative_position
    else:
        distance = target_index + (len(waypoints)-relative_position)
        
    position += distance
    
print(position)
