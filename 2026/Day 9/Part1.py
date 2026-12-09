BASE_PRINT_TIMES = {"|":2,
                    "-":3,
                    "F":5,
                    "7":7,
                    "L":11,
                    "J":13}

class Trace:
    directions = {}
    directions["up"] = (0,-1)
    directions["down"] = (0,1)
    directions["left"] = (-1,0)
    directions["right"] = (1,0)
    def __init__(self,symbol,position):
        self.symbol = symbol
        self.position = position
        self.connect_directions = []
        self.assign_directions()
            
    def assign_directions(self):
        if self.symbol == "|":
            self.connect_directions.append(self.directions["up"])
            self.connect_directions.append(self.directions["down"])
        elif self.symbol == "-":
            self.connect_directions.append(self.directions["left"])
            self.connect_directions.append(self.directions["right"])
        elif self.symbol == "F":
            self.connect_directions.append(self.directions["down"])
            self.connect_directions.append(self.directions["right"])
        elif self.symbol == "7":
            self.connect_directions.append(self.directions["down"])
            self.connect_directions.append(self.directions["left"])
        elif self.symbol == "L":
            self.connect_directions.append(self.directions["up"])
            self.connect_directions.append(self.directions["right"])
        elif self.symbol == "J":
            self.connect_directions.append(self.directions["up"])
            self.connect_directions.append(self.directions["left"])
            
    def guess(self):
        if self.symbol != ".":
            return None
        possible_connect_directions = []
        must_connect_directions = []
        for direction_name, direction_vector in self.directions.items():
            test_x = self.position[0] + direction_vector[0]
            test_y = self.position[1] + direction_vector[1]
            if 0 <= test_x < len(grid[0]) and 0 <= test_y < len(grid):
                other_trace = grid[test_y][test_x]
                if other_trace.symbol == ".":
                    possible_connect_directions.append(direction_name)
                    continue
                for test_direction in other_trace.connect_directions:
                    reverse_x = -test_direction[0]
                    reverse_y = -test_direction[1]
                    if reverse_x == direction_vector[0] and reverse_y == direction_vector[1]:
                        must_connect_directions.append(direction_name)
                    
                        
        if len(must_connect_directions) == 2:
            if "up" in must_connect_directions and "down" in must_connect_directions:
                self.symbol = "|"
            elif "left" in must_connect_directions and "right" in must_connect_directions:
                self.symbol = "-"
            elif "down" in must_connect_directions and "right" in must_connect_directions:
                self.symbol = "F"
            elif "down" in must_connect_directions and "left" in must_connect_directions:
                self.symbol = "7"
            elif "up" in must_connect_directions and "right" in must_connect_directions:
                self.symbol = "L"
            elif "up" in must_connect_directions and "left" in must_connect_directions:
                self.symbol = "J"
                
            self.assign_directions()
            return True
        else:
            combined_connects = must_connect_directions + possible_connect_directions
            if len(combined_connects) == 2:
                if "up" in combined_connects and "down" in combined_connects:
                    self.symbol = "|"
                elif "left" in combined_connects and "right" in combined_connects:
                    self.symbol = "-"
                elif "down" in combined_connects and "right" in combined_connects:
                    self.symbol = "F"
                elif "down" in combined_connects and "left" in combined_connects:
                    self.symbol = "7"
                elif "up" in combined_connects and "right" in combined_connects:
                    self.symbol = "L"
                elif "up" in combined_connects and "left" in combined_connects:
                    self.symbol = "J"
                    
                self.assign_directions()
                return True






grid = []
with open("Input.txt") as file:
    for y,line in enumerate(file):
        grid.append([])
        line = line.strip()
        for x,symbol in enumerate(line):
            trace = Trace(symbol,(x,y))
            grid[-1].append(trace)
            
change_made = True
while change_made == True:
    change_made = False
    for row in grid:
        for trace in row:
            if trace.guess() == True:
                change_made = True
                
# for row in grid:
#     print()
#     for trace in row:
#         print(trace.symbol,end="")
total_print_time = 0
for y,row in enumerate(grid):
    for x,trace in enumerate(row):
        if trace.symbol in BASE_PRINT_TIMES:
            base_print_time = BASE_PRINT_TIMES[trace.symbol]
            base_print_time *= (y + 1) + (x * 1000)
            total_print_time += base_print_time
            
            
            
print(total_print_time)
            
            
        
