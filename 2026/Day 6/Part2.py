light_connections = {}
disconnect_history = []

def get_active_connections(my_id,in_play_ids):
    all_connections = original_connections[my_id]
    active_connections = []
    for connection in all_connections:
        if connection in in_play_ids:
            active_connections.append(connection)
            
    return active_connections

def rotate(coordinate):
    new_x = coordinate[1]
    new_y = -coordinate[0]
    return (new_x,new_y)

def mirrorx(coordinate):
    new_x = -coordinate[0]
    new_y = coordinate[1]
    return (new_x,new_y)

def mirrory(coordinate):
    new_x = coordinate[0]
    new_y = -coordinate[1]
    return (new_x,new_y)

def display(coords,size):
    grid = [["." for _ in range(size)] for _ in range(size)]
    for pos in coords:
        new_x = pos[0] + size // 2
        new_y = pos[1] + size // 2 
        grid[new_y][new_x] = "#"
    print()
    for line in grid:
        print("".join(line))

with open("Input.txt") as file:
    for line in file:
        line = line.strip()
        light1,other_lights = line.split("-")
        light1 = int(light1)
        if "," in other_lights:
            other_lights = other_lights.split(",")
        else:
            other_lights = [other_lights]
            
        if not light1 in light_connections:
            light_connections[light1] = []
        for light2 in other_lights:
            light2 = int(light2)
            if light2 not in light_connections:
                light_connections[light2] = []
                
            light_connections[light1].append(light2)
            light_connections[light2].append(light1)
            
original_connections = {}
square_size = int(len(light_connections) ** 0.5)
for light_id,connections in light_connections.items():
    original_connections[light_id] = list(connections)
ring_num = 0
while len(light_connections) > 9:
    ring_num += 1
    too_unplug = []
    for light_id,connections in light_connections.items():
        if len(connections) <= 2:
            too_unplug.append(light_id)
            disconnect_history.append((light_id,ring_num))

    for light_id in too_unplug:
        light_connections.pop(light_id)
        
    for light_id,connections in light_connections.items():
        for unplug_id in too_unplug:
            if unplug_id in connections:
                connections.remove(unplug_id)
            

for light_id,connections in light_connections.items():
    if len(connections) == 4:
        center_id = light_id
        break
    
light_coordinates = {}
current_lights = list(light_connections.keys())
#abcd = list(light_connections.keys())
light_coordinates[center_id] = (0,0)

# get started with directions
first_batch = []
pokers = []
stop_flag = False
ring_number = -1
while stop_flag == False:
    current_light,rn = disconnect_history.pop(-1)
    if ring_number == -1:
        ring_number = rn
    if ring_number != rn:
        disconnect_history.append((current_light,rn))
        break
    #abcd.append(current_light)
    if len(get_active_connections(current_light,current_lights)) == 2:
        first_batch.append(current_light)
    else:
        pokers.append(current_light)


anchor_id = first_batch.pop()
light_coordinates[anchor_id] = (1,1)
for other_id in first_batch:
    for another_other in original_connections[anchor_id]:
        if another_other in original_connections[other_id]:
            break
    else:
        light_coordinates[other_id] = (-1,-1)
        first_batch.remove(other_id)
        
in_betweener = first_batch.pop()
light_coordinates[in_betweener] = (1,-1)
in_betweener = first_batch.pop()
light_coordinates[in_betweener] = (-1,1)

for light_id in current_lights:
    if light_id == center_id:
        continue
    #print(light_id,original_connections[light_id])
    positioned = []
    for connected in original_connections[light_id]:
        if connected in light_coordinates and connected != center_id:
            positioned.append(connected)
    # take avg to find possies
    x1,y1 = light_coordinates[positioned[0]]
    x2,y2 = light_coordinates[positioned[1]] 
    my_x = int((x1 + x2) / 2)
    my_y = int((y1 + y2) / 2)
    light_coordinates[light_id] = (my_x,my_y)

for poke in pokers:
    for og_con in original_connections[poke]:
        if og_con in light_coordinates:
            connected_x,connected_y = light_coordinates[og_con]
            if connected_x > 0:
                connected_x += 1
            elif connected_x < 0:
                connected_x -= 1
            elif connected_y > 0:
                connected_y += 1
            elif connected_y < 0:
                connected_y -= 1
            break
    light_coordinates[poke] = (connected_x,connected_y)

prev_ring = -1
pending_coords = []
#display(list(light_coordinates.values()),square_size)
while len(disconnect_history) > 0:   
    to_reconnect_id,ring_num = disconnect_history.pop()
    if prev_ring == -1:
        prev_ring = ring_num
    if ring_num != prev_ring:
        prev_ring = ring_num
        for lid,coords in pending_coords:
            light_coordinates[lid] = coords
        #display(list(light_coordinates.values()),square_size)
    connect_count = 0
    connected_coords = []
    for connection in original_connections[to_reconnect_id]:
        if connection in light_coordinates:
            connect_count += 1
            connected_coords.append(light_coordinates[connection])
            
     
    if connect_count == 1:
        new_x,new_y = connected_coords[0]

        if new_x > 0:
            new_x += 1
        elif new_x < 0:
            new_x -= 1
        elif new_y > 0:
            new_y += 1
        elif new_y < 0:
            new_y -= 1
    elif connect_count == 2:
        x1,y1 = connected_coords[0]
        x2,y2 = connected_coords[1]

        if x1 < 0 or x2 < 0:
            new_x = min(x1,x2)
        else:
            new_x = max(x1,x2)
        if y1 < 0 or y2 <0:
            new_y = min(y1,y2)
        else:
            new_y = max(y1,y2)
    else:
        print("oh no")

    pending_coords.append((to_reconnect_id,(new_x,new_y)))
    last_coords = (new_x,new_y)
    

    
target_coords = [(47,30),(29,59),(56,35)]
# find translation
#print(light_coordinates[1])
#print(light_coordinates[2])
#print(light_coordinates[3])

translation_x = target_coords[0][0]
translation_y = target_coords[0][1]

relative_target2 = (target_coords[1][0] - translation_x,target_coords[1][1] - translation_y)
relative_target3 = (target_coords[2][0] - translation_x,target_coords[2][1] - translation_y)

translation_x = light_coordinates[1][0]
translation_y = light_coordinates[1][1]

relative_light2 = (light_coordinates[2][0] - translation_x,light_coordinates[2][1] - translation_y)
relative_light3 = (light_coordinates[3][0] - translation_x,light_coordinates[3][1] - translation_y)
relative_answer_light = (light_coordinates[2026][0] - translation_x,light_coordinates[2026][1] - translation_y)
#print(relative_target2,relative_target3)

mirroredx = False
mirroredy = False
rot_count = 0
while relative_light2 != relative_target2 and relative_light3 != relative_target3:
    if mirroredx == True and mirroredy == True:
        mirroredx,mirroredy = False,False
        relative_light2 = mirrory(mirrorx(relative_light2))
        relative_light3 = mirrory(mirrorx(relative_light3))
        rot_count += 1
        relative_light2 = rotate(relative_light2)
        relative_light3 = rotate(relative_light3)
    elif mirroredx == False:
        mirroredx = True
        relative_light2 = mirrorx(relative_light2)
        relative_light3 = mirrorx(relative_light3)
    elif mirroredy == False:
        mirroredy = True
        relative_light2 = mirrory(relative_light2)
        relative_light3 = mirrory(relative_light3)
        
#print(rot_count,mirroredx,mirroredy)
translation = (translation_x,translation_y)

for rot in range(rot_count):
    relative_answer_light = rotate(relative_answer_light)
    translation = rotate(translation)
    
if mirroredx:
    relative_answer_light = mirrorx(relative_answer_light)
    translation = mirrorx(translation)
if mirroredy:
    relative_answer_light = mirrory(relative_answer_light)
    translation = mirrory(translation)
    
    
ax = relative_answer_light[0] + target_coords[0][0]
ay = relative_answer_light[1] + target_coords[0][1]

tx = relative_light2[0] + target_coords[0][0]
ty = relative_light2[1] + target_coords[0][1]
# probably the most cursed way to get the answer :D
print(ax,ay)

    
    
    
    
    
            