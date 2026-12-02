WAYPOINTS = "roygbv"

def get_distance(position,target):
    relative_position = position % len(WAYPOINTS)
    target_index = WAYPOINTS.index(target)
    if relative_position < target_index:
        distance = target_index - relative_position
    else:
        distance = target_index + (len(WAYPOINTS)-relative_position)
        
    return distance


with open("Input.txt") as file:
    program = file.read().strip()
    

program_dict = {}
for target in program:
    if target in program_dict:
        program_dict[target] += 1
    else:
        program_dict[target] = 1
    
current_position = 0  
while len(program_dict) > 0:
    best_distance = 0
    best_target = None
    for possible_target in program_dict.keys():
        distance = get_distance(current_position,possible_target)
        if distance > best_distance:
            best_distance = distance
            best_target = possible_target
    
    total_distance = best_distance
    total_distance += (program_dict[best_target]-1) * len(WAYPOINTS)
    current_position += total_distance
    program_dict.pop(best_target)
    
print(current_position)
