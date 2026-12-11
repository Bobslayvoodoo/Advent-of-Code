## IT IS COMPLETE YES HOORAY WOOOP
# could 100% benifit from a 4th rewrite so much junk in here: human slop :)


TARGET = "X"
class Location:
    def __init__(self,pos,base,is_real):
        self.pos = pos
        self.base = base
        self.is_real = is_real
    def __repr__(self):
        text = [str(self.pos),", ",str(self.base)]
        return "".join(text)

class Instruction:
    def __init__(self,raw_data):
        self.name = raw_data[0]
        if raw_data[2] == "between":
            self.operator = "between"
            self.operands = []
            self.operands.append(raw_data[3])
            self.operands.append(raw_data[5])
        else:
            self.operator = "from"
            self.operand = raw_data[-1]
            coordinates = raw_data[2].split(",")
            self.offset = (int(coordinates[0]),int(coordinates[1]))
            
    def __repr__(self):
        if self.operator == "from":
            text = [self.name," is ",str(self.offset), " from ", self.operand]
        else:
            text = [self.name, " is between ",self.operands[0]," and ",self.operands[1] ]
        return "".join(text)
    
    def calculate(self):
        if self.operator == "between":
            self.calculate_between()
        elif self.operator == "from":
            self.calculate_from()
            
    def calculate_from(self):
        start_location = None
        if self.operand in locations:
            if self.name not in locations:
                start_location = locations[self.operand]
                target_name = self.name
                offset_x = self.offset[0]
                offset_y = self.offset[1]
        elif self.name in locations:
            if self.operand not in locations:
                start_location = locations[self.name]
                target_name = self.operand
                offset_x = -self.offset[0]
                offset_y = -self.offset[1]

        if start_location:
            start_pos = start_location.pos
            new_x = start_pos[0] + offset_x
            new_y = start_pos[1] + offset_y
            new_pos = (new_x,new_y)
            new_location = Location(new_pos,start_location.base,start_location.is_real)
            locations[target_name] = new_location
            
        else:
            if self.operand in fake_locations:
                fake_list = fake_locations[self.operand]
                target_name = self.name
                offset_x = self.offset[0]
                offset_y = self.offset[1]
                for fake in fake_list:
                    copy_flag = False
                    start_pos = fake.pos
                    new_x = start_pos[0] + offset_x
                    new_y = start_pos[1] + offset_y
                    if target_name not in fake_locations:
                        fake_locations[target_name] = []
                    else:
                        for other_fake in fake_locations[target_name]:
                            if other_fake.base == fake.base:
                                copy_flag = True
                                break
                    if copy_flag == False:
                        new_pos = (new_x,new_y)
                        new_location = Location(new_pos,fake.base,fake.is_real)
                        fake_locations[target_name].append(new_location)
                
                
                
            if self.name in fake_locations:
                fake_list = fake_locations[self.name]
                target_name = self.operand
                offset_x = -self.offset[0]
                offset_y = -self.offset[1]
                for fake in fake_list:
                    copy_flag = False
                    start_pos = fake.pos
                    new_x = start_pos[0] + offset_x
                    new_y = start_pos[1] + offset_y
                    if target_name not in fake_locations:
                        fake_locations[target_name] = []
                    else:
                        for other_fake in fake_locations[target_name]:
                            if other_fake.base == fake.base:
                                copy_flag = True
                                break
                    if copy_flag == False:
                        new_pos = (new_x,new_y)
                        new_location = Location(new_pos,fake.base,fake.is_real)
                        fake_locations[target_name].append(new_location)
                    

                
                
    
    def calculate_between(self):
        flag_name_located = self.name in locations
        flag_operand0_located = self.operands[0] in locations
        flag_operand1_located = self.operands[1] in locations
        if flag_name_located and flag_operand0_located and flag_operand1_located:
            return
        
        if not flag_name_located and flag_operand0_located and flag_operand1_located: # classic
            pos1 = locations[self.operands[0]].pos
            pos2 = locations[self.operands[1]].pos
            x = int((pos1[0]+pos2[0]) // 2)
            y = int((pos1[1]+pos2[1]) // 2)
            new_pos = (x,y)
            new_location = Location(new_pos,self.name,True)
            locations[self.name] = new_location
            
        elif flag_name_located and (flag_operand0_located or flag_operand1_located): # use self and 1 other to know 2nd other
            if flag_operand0_located:
                target_name = self.operands[1]
                start_pos = locations[self.operands[0]].pos
            else:
                target_name = self.operands[0]
                start_pos = locations[self.operands[1]].pos
                
            middle_pos = locations[self.name].pos
    
            x = (middle_pos[0] - start_pos[0]) + middle_pos[0]
            y = (middle_pos[1] - start_pos[1]) + middle_pos[1]
            new_pos = (x,y)
            new_location = Location(new_pos,self.name,True)
            locations[target_name] = new_location
            
        if not flag_name_located and (flag_operand0_located or flag_operand1_located): # find another between that overlaps with me
            if flag_operand0_located:
                known1_pos = locations[self.operands[0]].pos
            else:
                known1_pos = locations[self.operands[1]].pos
            
            my_set = set()
            my_set.add(self.name)
            my_set.add(self.operands[0])
            my_set.add(self.operands[1])
            for other_instruction in instructions:
                if self == other_instruction or other_instruction.operator == "from":
                    continue
                other_set = set()
                other_set.add(other_instruction.name)
                other_set.add(other_instruction.operands[0])
                other_set.add(other_instruction.operands[1])
                
                union_set = my_set | other_set
                intersect_set = my_set & other_set
                difference2 = other_set - my_set
                difference1 = my_set - other_set
                diff2 = set(difference2).pop()
                
                if len(union_set) == 4 and diff2 not in locations and self.name == other_instruction.name:
                    
                    new_location = Location(known1_pos,None,True)
                    locations[diff2] = new_location
            
                if len(union_set) == 4 and diff2 in locations: # 4 points
                    continue # not even used omg # needs updating with new pos anyway
                    current_x = known1_pos[0]
                    current_y = known1_pos[1]
                    known2_pos = locations[set(difference2).pop()]
                    if self.name != other_instruction.name:
                        dx = (known2_pos[0] - known1_pos[0])//3
                        dy = (known2_pos[1] - known1_pos[1])//3
                        if not ((known2_pos[0] - known1_pos[0])/3).is_integer():
                            print("OOOOHHHH NOOOOOOOO")
                            print(self,other_instruction)
                            print(known1_pos,known2_pos)
                            
                            return
                        calc1_name = self.name
                        current_x += dx
                        current_y += dy
                        if calc1_name in locations and locations[calc1_name]!= (current_x,current_y):
                            print("right DOUBLE frik")
                        else:
                            locations[calc1_name] = (current_x,current_y)
                        calc2_name = other_instruction.name
                        current_x += dx
                        current_y += dy
                        if calc2_name in locations and locations[calc2_name]!= (current_x,current_y):
                            print("right DOUBLE frik")
                        else:
                            locations[calc2_name] = (current_x,current_y)
                        
                test_diff = set(difference2)
                
                if len(intersect_set) == 1 and (test_diff.pop() in locations or test_diff.pop() in locations): # 5 points
                    continue # you cant make such a bold assumption # needs updating with new pos aswell so dont bother
                    intersector = set(intersect_set).pop()
                    if intersector in other_instruction.operands and intersector != self.name and intersector not in locations:
                        if self.name != other_instruction.name:
                            pos1 = known1_pos
                            for l in difference2:
                                if l in locations:
                                    pos2 = locations[l]
                            x = int((pos1[0]+pos2[0]) // 2)
                            if not ((pos1[0]+pos2[0]) / 2).is_integer():
                                print("oh gosh")
                                print(self,other_instruction)
                                print(known1_pos,pos2)
                                return
                            y = int((pos1[1]+pos2[1]) // 2)
                            shared = set(intersect_set).pop()
                            if shared in locations:
                                print("right frik")
                                return
                            
                            locations[shared] = (x,y)
                
        elif flag_name_located and not flag_operand0_located and not flag_operand1_located: # create fakes
            my_pos = locations[self.name].pos        
            x1 = my_pos[0] - 1
            y1 = my_pos[1] - 1
            if self.operands[0] not in fake_locations:
                fake_locations[self.operands[0]] = []
                
            new_pos = (x1,y1)
            new_location = Location(new_pos,self.name,False)
            fake_locations[self.operands[0]].append(new_location)
            x2 = my_pos[0] + 1
            y2 = my_pos[1] + 1
            if self.operands[1] not in fake_locations:
                fake_locations[self.operands[1]] = []
            new_pos = (x2,y2)
            new_location = Location(new_pos,self.name,False)
            fake_locations[self.operands[1]].append(new_location)
            
        if not flag_name_located and self.operands[0] in fake_locations and self.operands[1] in fake_locations: # use fakes
            for fake1 in fake_locations[self.operands[0]]:
                for fake2 in fake_locations[self.operands[1]]:
                    if fake1.base == fake2.base:
                        break
                if fake1.base == fake2.base:
                        break

            if fake1.base == fake2.base:
                pos1 = fake1.pos
                pos2 = fake2.pos
                x = int((pos1[0]+pos2[0]) // 2)
                y = int((pos1[1]+pos2[1]) // 2)
                new_pos = (x,y)
                new_location = Location(new_pos,self.name,True)
                locations[self.name] = new_location
    
def get_links(name):
    links = []
    for i in instructions:
        if name == i.name:
            if i.operator == "from":
                links.append(i.operand)
            else:
                links += i.operands
        elif i.operator == "from":
            if name == i.operand:
                links.append(i.name)
        else:
            if name in i.operands:
                links.append(i.name)
                templ = list(i.operands)
                templ.remove(name)
                links += templ
    return links
    
    
    
    
locations = {}
fake_locations = {}
instructions = []
with open("Input.txt") as file:
    for line in file:
        line = line.strip().split(" ")
        name = line[0]
        if line[2] == "at":
            coordinates = line[3].split(",")
            x = int(coordinates[0])
            y = int(coordinates[1])
            pos = (x,y)
            new_location = Location(pos,None,True)
            locations[name] = new_location
        else:
            new_instruction = Instruction(line)
            instructions.append(new_instruction)
            

previous_location_length = 0
previous_fake_location_length = 0
while TARGET not in locations:
    for instruction in instructions:
        instruction.calculate()
    location_length = len(locations)
    fake_location_length = len(fake_locations)
    if previous_location_length == location_length and fake_location_length == previous_fake_location_length:
        break
    previous_location_length = location_length
    previous_fake_location_length = fake_location_length
    #print(fake_location_length,previous_location_length)
    
if TARGET in locations:
    print(locations[TARGET])
else:
    print(previous_location_length)
    print("sorry cap we didnt get the target")
    

# the real hero down here VVVV
queue = ["X"]
explored = []
distances = {}
backs = {}
result = 0
while len(queue) > 0:
    current = queue.pop(0)
    for adjacent in get_links(current):
        if adjacent not in explored:
            explored.append(adjacent)
            if adjacent in locations:
                pass
            else:
                print(adjacent)
                queue.append(adjacent)
            backs[adjacent] = current
    
    
    