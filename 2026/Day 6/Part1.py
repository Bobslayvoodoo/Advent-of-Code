light_connections = {}
#spiral in?
# no directions so you have to hug the edges to be sure? right?
# disconnect as you go round?
# once 9 lights left middle is one with 4 connections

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
            
while len(light_connections) > 9:
    too_unplug = []
    for light_id,connections in light_connections.items():
        if len(connections) <= 2:
            too_unplug.append(light_id)
            
    for light_id in too_unplug:
        light_connections.pop(light_id)
        
    for light_id,connections in light_connections.items():
        for unplug_id in too_unplug:
            if unplug_id in connections:
                connections.remove(unplug_id)
            
for light_id,connections in light_connections.items():
    if len(connections) == 4:
        print(light_id)
        break
            