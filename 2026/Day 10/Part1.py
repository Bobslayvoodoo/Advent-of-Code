class Region:
    def __init__(self,wall_locations,robot_locations,shelter_locations):
        self.wall_locations = wall_locations
        self.robots = robot_locations
        self.shelters = shelter_locations
        
    def get_adjacent_pos(self,center):
        adjacents = []
        for direction in ((1,0),(0,1),(-1,0),(0,-1)):
            new_x = center[0] + direction[0]
            new_y = center[1] + direction[1]
            new_pos = (new_x,new_y)
            if new_pos not in self.wall_locations:
                adjacents.append(new_pos)
        return adjacents
            
        
    def solve(self):
        total = 0
        for robot_location in self.robots:
            queue = [robot_location]
            explored = []
            distances = {}
            distances[robot_location] = 0
            result = 0
            while len(queue) > 0:
                current = queue.pop(0)
                if current in self.shelters:
                    result = distances[current]
                for adjacent in self.get_adjacent_pos(current):
                    if adjacent not in explored:
                        explored.append(adjacent)
                        distances[adjacent] = distances[current] + 1
                        queue.append(adjacent)
            total += result
        return total


regions = []
with open("Input.txt") as file:
    robots = []
    walls = []
    shelters = []
    y = -1
    for line in file:
        line = line.strip()
        if line == "":
            y = -1
            new_region = Region(walls,robots,shelters)
            regions.append(new_region)
            robots = []
            walls = []
            shelters = []
            continue
        y += 1
        for x,character in enumerate(line):
            if character == "#":
                walls.append((x,y))
            elif character == "@":
                robots.append((x,y))
            elif character == "S":
                shelters.append((x,y))
    new_region = Region(walls,robots,shelters)
    regions.append(new_region)
                
total = 1                
for region in regions:
    total *= region.solve()
    
print(total)
    
    
                