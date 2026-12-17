BASE_PRINT_TIMES = {"|":2,
                    "-":3,
                    "F":5,
                    "7":7,
                    "L":11,
                    "J":13}
#could definitely do with another rewrite, prune some of this old code
# gets the answer within 20 minutes, not too bad I say

class Grid:
    def __init__(self,grid_list=None,old_grid=None):
        self.grid = []
        self.loose_ends = []
        self.depth = 0
        if old_grid == None:
            self.last_changed_pos = None
            self.max_loop_size = 0
            self.finder_results_valid = False
            self.loop_size = None
            self.loop_dict = {}
            
            for y,line in enumerate(grid_list):
                self.grid.append([])
                for x,symbol in enumerate(line):
                    trace = Trace(symbol,(x,y),self)
                    self.grid[-1].append(trace)
                    if symbol != "#":
                        self.max_loop_size += 1
        else:
            self.depth = old_grid.depth + 1
            self.max_loop_size = old_grid.max_loop_size
            self.loop_size = old_grid.loop_size
            self.last_changed_pos = old_grid.last_changed_pos
            self.finder_results_valid = False
            for row in old_grid.grid:
                self.grid.append([])
                for trace in row:
                    new_trace = Trace(trace.symbol,trace.position,self)
                    self.grid[-1].append(new_trace)

            
            for trace in old_grid.loose_ends:
                trace_pos = trace.position
                new_trace = self.get_trace(trace_pos)
                self.loose_ends.append(new_trace)
            self.loop_closed = old_grid.loop_closed
            self.loop_crashed = old_grid.loop_crashed
            self.loop_dict = dict(old_grid.loop_dict) # positions so its ok

    def get_print_time(self):
        total_print_time = 0
        for y,row in enumerate(self.grid):
            for x,trace in enumerate(row):
                if trace.symbol in BASE_PRINT_TIMES:
                    base_print_time = BASE_PRINT_TIMES[trace.symbol]
                    base_print_time *= (y + 1) + (x * 1000)
                    total_print_time += base_print_time
        return total_print_time

    def show(self):
        for row in self.grid:
            symbol_row = []
            for trace in row:
                symbol_row.append(trace.symbol)
            print("".join(symbol_row))

    def show_loop(self):
        for row in self.grid:
            symbol_row = []
            for trace in row:
                if trace.position in self.loop_dict:
                    symbol_row.append("X")
                elif trace in self.loose_ends:
                    symbol_row.append("O")
                else:
                    symbol_row.append(trace.symbol)
            print("".join(symbol_row))

    def change_symbol_at_pos(self,pos,new_symbol):
        trace = self.get_trace(pos)
        if trace:
            self.finder_results_valid = False
            trace.change_symbol(new_symbol)
                    
    def get_trace(self,trace_pos):
        if 0 <= trace_pos[0] < len(self.grid[0]) and 0 <= trace_pos[1] < len(self.grid):
            return self.grid[trace_pos[1]][trace_pos[0]]

    def loop_extender(self): # as it says on the tin extends the current loop
        if len(self.loose_ends) == 0:
            print("There is no loop for me to extend dear")
            return

        queue = []
        loose_ends = list(self.loose_ends)
        for trace in self.loose_ends:
            if trace.symbol != ".":
                queue.append(trace)
                loose_ends.remove(trace)
        
        while len(queue) > 0:
            current_trace = queue.pop(0)
            self.loop_dict[current_trace.position] = True
            attached_count = 0
            for next_direction in current_trace.connect_directions:
                new_x = current_trace.position[0] + next_direction[0]
                new_y = current_trace.position[1] + next_direction[1]
                next_trace = self.get_trace((new_x,new_y))
                
                if next_trace and next_trace.symbol not in "#." and current_trace.am_i_connected_to(next_trace):
                    if next_trace.position in self.loop_dict:
                        attached_count += 1
                    else:
                        queue.append(next_trace)
                elif next_trace and next_trace.symbol != ".":
                    self.loop_crashed = True
                elif next_trace:
                    loose_ends.append(next_trace)
                else:
                    self.loop_crashed = True
            if attached_count == 2:
                self.loop_closed = True
                self.loop_size = len(self.loop_dict)
                self.loose_ends = []
                return
            
        self.loop_size = len(self.loop_dict)
        self.loose_ends = loose_ends

    def start_my_loop(self):
        free_traces = []
        for row in self.grid:
            for trace in row:
                if trace.symbol not in "#.":
                    free_traces.append(trace)



        while len(free_traces) > 0:
            start_trace = free_traces[0]
            current_loop = {}
            queue = [start_trace]
            loose_ends = []
            loop_closed = False
            loop_crashed = False
            while len(queue) > 0:
                current_trace = queue.pop(0)
                free_traces.remove(current_trace)
                current_loop[current_trace.position] = True
                attached_count = 0
                for next_direction in current_trace.connect_directions:
                    new_x = current_trace.position[0] + next_direction[0]
                    new_y = current_trace.position[1] + next_direction[1]
                    next_trace = self.get_trace((new_x,new_y))
                    
                    if next_trace and next_trace.symbol not in "#." and current_trace.am_i_connected_to(next_trace):
                        if next_trace.position in current_loop:
                            attached_count += 1
                        else:
                            queue.append(next_trace)
                    elif next_trace.symbol != ".":
                        loop_crashed = True
                        print("I would hope this wouldn't happen")
                    else:
                        loose_ends.append(next_trace)
                if attached_count == 2:
                    loop_closed = True
            if len(current_loop) > len(self.loop_dict):
                self.loop_dict = current_loop
                self.loop_size = len(current_loop)
                self.loop_closed = loop_closed
                self.loop_crashed = loop_crashed
                self.loose_ends = loose_ends

    def is_loop_closed(self,start_pos):
        queue = [self.get_trace(start_pos)]
        current_loop = {}
        while len(queue) > 0:
            current_trace = queue.pop(0)
            current_loop[current_trace.position] = True
            attached_count = 0
            for next_direction in current_trace.connect_directions:
                new_x = current_trace.position[0] + next_direction[0]
                new_y = current_trace.position[1] + next_direction[1]
                next_trace = self.get_trace((new_x,new_y))
                if next_trace and next_trace.symbol not in "#." and current_trace.am_i_connected_to(next_trace):
                    if next_trace.position in current_loop:
                        attached_count += 1
                    else:
                        queue.append(next_trace)
                elif next_trace and next_trace.symbol != ".":
                    loop_crashed = True
                    print("I would hope this wouldn't happen 2")
                else:
                    return False
            if attached_count == 2:
                return True
        return False


    def safe_fill_gaps(self): # True is good, none is neutral, false is bad
        check_list = []
        changed = []
        if self.last_changed_pos:
            for direction in Trace.directions.values():
                new_x = self.last_changed_pos[0] + direction[0]
                new_y = self.last_changed_pos[1] + direction[1]
                new_pos = (new_x,new_y)
                check_list.append(new_pos)

            while len(check_list) > 0:
                current_check_pos = check_list.pop(0)
                current_trace = self.get_trace(current_check_pos)
                if current_trace:
                    result = current_trace.guess()
                    if result == True:
                        changed.append(current_trace)
                        for direction in Trace.directions.values():
                            new_x = current_trace.position[0] + direction[0]
                            new_y = current_trace.position[1] + direction[1]
                            new_pos = (new_x,new_y)
                            check_list.append(new_pos)
                    elif result == False:
                        return False
        else:
            change_made = True
            while change_made == True:
                change_made = False
                for row in self.grid:
                    for trace in row:
                        result = trace.guess()
                        if result == True:
                            change_made = True
                        elif result == False:
                            print("surely you can't be serious")
        return changed

    def flood_check(self): # True for its ok. False is problem; cant solve
        found = []
        for flood_start in self.loose_ends:
            queue = [flood_start]
            while len(queue) > 0:
                current_trace = queue.pop(0)
                if current_trace.symbol == ".":
                    check_directions = current_trace.directions.values()
                else:
                    check_directions = current_trace.connect_directions
                    
                for direction in check_directions:
                    new_x = current_trace.position[0] + direction[0]
                    new_y = current_trace.position[1] + direction[1]
                    new_pos = (new_x,new_y)
                    if new_pos in self.loop_dict:
                        continue
                    new_trace = self.get_trace(new_pos)
                    if new_trace == None or new_trace.symbol == "#":
                        if current_trace.symbol != ".":
                            input("OH")
                        continue
                    if new_trace in found:
                        continue
                    if new_trace.symbol != ".":
                        reverse_x = -direction[0]
                        reverse_y = -direction[1]
                        needed_direction = (reverse_x,reverse_y)
                        if needed_direction not in new_trace.connect_directions:
                            continue
                    found.append(new_trace)
                    queue.append(new_trace)

        return self.max_loop_size == len(found)+self.loop_size

    def quick_flood_check(self):
        found = []
        maybe_inside = False
        max_flood_size = 200
        loop_on_row = False
        loop_encountered = False
        for row in self.grid:
            previous = None
            for trace_start in row:
                if trace_start in self.loop_dict:
                    loop_encountered = True
                    loop_on_row = True
                if previous == None:
                    previous = trace_start
                    continue
                
                if maybe_inside == False:
                    if previous.position in self.loop_dict and trace_start.symbol != "#" and trace_start.position not in self.loop_dict:
                        maybe_inside = True
                else:
                    if previous.symbol != "#" and trace_start.position in self.loop_dict and previous.position not in self.loop_dict:
                        maybe_inside = False
                        max_flood_size = 2000
                        result,current_found = self.flood_check_on_trace(previous,max_flood_size)
                        if result == "enclosed":
                            return result
                        found += list(current_found)

                
                        
                previous = trace_start

            if maybe_inside and trace_start.symbol != "#" and trace_start.position not in self.loop_dict:
                max_flood_size = 100
                result,current_found = self.flood_check_on_trace(trace_start,max_flood_size)
                if result == "enclosed":
                    return result
                found += list(current_found)
            if loop_on_row == False and loop_encountered == True:
                return "fine"
        return "fine"

    def flood_check_on_trace(self,flood_start,limit):
        found = []
        checked_count = 0
        queue = [flood_start]
        while len(queue) > 0:
            current_trace = queue.pop(0)
            checked_count += 1
            if checked_count > limit:
                return "limit_reached",found
            if current_trace.symbol == ".":
                check_directions = current_trace.directions.values()
            else:
                check_directions = current_trace.connect_directions
                
            for direction in check_directions:
                new_x = current_trace.position[0] + direction[0]
                new_y = current_trace.position[1] + direction[1]
                new_pos = (new_x,new_y)
                if new_pos in self.loop_dict:
                    continue
                new_trace = self.get_trace(new_pos)
                if new_trace == None or new_trace.symbol == "#":
                    continue
                if new_trace in found:
                    continue
                if new_trace in self.loose_ends:
                    return "fine",found
                if new_trace.symbol != ".":
                    reverse_x = -direction[0]
                    reverse_y = -direction[1]
                    needed_direction = (reverse_x,reverse_y)
                    if needed_direction not in new_trace.connect_directions:
                        continue
                found.append(new_trace)
                queue.append(new_trace)
        return "enclosed",found

    def get_loop_essence(self): # position of all in loop and position of loose ends should be a unique ID for the essence of a loop right???
        loop_positions = dict(self.loop_dict)
        loose_positions = []
        for trace in self.loose_ends:
            loose_positions.append(trace)

        essence = (loop_positions,loose_positions)
        return essence

    def compare_essence(self,essence):
        loop_positions,loose_positions = essence
        if len(loose_positions) != len(self.loose_ends):
            return False
        for trace in self.loose_ends:
            if not trace.position in loose_positions:
                return False

        if len(loop_positions) != len(self.loop_dict):
            return False
        
        for pos in loop_positions.keys():
            if not pos in self.loop_dict:
                return False
            
        return True

class Trace:
    directions = {}
    directions["up"] = (0,-1)
    directions["down"] = (0,1)
    directions["left"] = (-1,0)
    directions["right"] = (1,0)
    def __init__(self,symbol,position,parent):
        self.parent = parent
        self.symbol = symbol
        self.position = position
        self.connect_directions = []
        self.assign_directions()
    
    def __repr__(self):
        return self.symbol + " " + str(self.position)
    
    def change_symbol(self,new_symbol):
        self.symbol = new_symbol
        self.assign_directions()
        self.parent.finder_results_valid = False
        self.parent.last_changed_pos = self.position
            
    def assign_directions(self):
        self.connect_directions = []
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
            
    def am_i_connected_to(self,other_trace):
        if other_trace.symbol == "." or other_trace.symbol == "#":
            return False
        for direction_vector in self.connect_directions:
            from_me_x = self.position[0] + direction_vector[0]
            from_me_y = self.position[1] + direction_vector[1]
            if other_trace.position == (from_me_x,from_me_y):
                for test_direction in other_trace.connect_directions:
                    from_them_x = other_trace.position[0] + test_direction[0]
                    from_them_y = other_trace.position[1] + test_direction[1]
                    if self.position == (from_them_x,from_them_y):
                        return True
                
        return False
            
    def guess(self):
        if self.symbol != ".":
            return None
        possible_connect_directions = []
        must_connect_directions = []
        for direction_name, direction_vector in self.directions.items():
            test_x = self.position[0] + direction_vector[0]
            test_y = self.position[1] + direction_vector[1]
            test_pos = (test_x,test_y)
            other_trace = self.parent.get_trace(test_pos)
            if other_trace != None:
                if other_trace.symbol == ".":
                    possible_connect_directions.append(direction_name)
                    continue
                for test_direction in other_trace.connect_directions:
                    reverse_x = -test_direction[0]
                    reverse_y = -test_direction[1]
                    if reverse_x == direction_vector[0] and reverse_y == direction_vector[1]:
                        must_connect_directions.append(direction_name)
                        break
                    
                        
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
        elif len(must_connect_directions) > 2:
            return False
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
            elif len(combined_connects) < 2:
                return False

    def worth_even_checking(self):
        for direction in self.directions.values():
            new_x = self.position[0] + direction[0]
            new_y = self.position[1] + direction[1]
            other_trace = self.parent.get_trace((new_x,new_y))
            if direction in self.connect_directions:
                if other_trace == None:
                    return False
                if other_trace.symbol == "#":
                    return False
                if other_trace.symbol != "." and self.am_i_connected_to(other_trace) == False:
                    return False
            else: # have i caused another to become a splat
                if other_trace:
                    for other_direction in other_trace.connect_directions:
                        check_x = other_trace.position[0] + other_direction[0]
                        check_y = other_trace.position[1] + other_direction[1]
                        if (check_x,check_y) == self.position:
                            if self.am_i_connected_to(other_trace) == False:
                                return False
        return True

grid = []
with open("Input.txt") as file:
    for y,line in enumerate(file):
        grid.append(list(line.strip()))
            
starting_grid = Grid(grid)
starting_grid.safe_fill_gaps()
starting_grid.start_my_loop()

symbols = list(BASE_PRINT_TIMES.keys())[::-1]
grid_stack = [starting_grid]
grids_checked = 0
target_loop_size = starting_grid.max_loop_size
winner = None

while winner == None and len(grid_stack) > 0:
    current_grid = grid_stack.pop(0)
    grids_checked += 1
    print(grids_checked,len(grid_stack),current_grid.depth)
    changed_traces = current_grid.safe_fill_gaps()
    if changed_traces == False:
        continue
    current_grid.loop_extender()
    if current_grid.loop_crashed == True:
        continue
    if current_grid.loop_closed == True and current_grid.loop_size == target_loop_size:
        winner = current_grid
        break


    if len(current_grid.loose_ends) > 2:
        current_grid.show_loop()
        print("IMPOSSIBLE")

    if current_grid.loop_closed:
        continue

    founda_closed = False
    for trace in changed_traces:
        founda_closed = current_grid.is_loop_closed(trace.position)
        if founda_closed:
            break
    if founda_closed:
        continue

    quick_flood_result = current_grid.quick_flood_check()
    if quick_flood_result == "enclosed":
        continue

    # slow_flood_result = current_grid.flood_check()
    # if slow_flood_result == False :
    #     if quick_flood_result == "enclosed":
    #         print("MATCH")
    #     else:
    #         print("SLOW BETTER")
    #     continue

    #print()
    #current_grid.show_loop()
    
    if len(current_grid.loose_ends) == 0:
        continue
    option = current_grid.loose_ends[0] # only add one cus if its a closed loop adding both would mean i do what ive already done just in reverse sorta
    for symbol in symbols:
        option.change_symbol(symbol)
        if option.worth_even_checking():
            new_grid = Grid(old_grid=current_grid)
            grid_stack.insert(0,new_grid)

        option.change_symbol(".")


if winner:
    #winner.show()
    #print(winner.is_loop_closed((0,0)))
    print(winner.get_print_time())
else:
    print("nope")
