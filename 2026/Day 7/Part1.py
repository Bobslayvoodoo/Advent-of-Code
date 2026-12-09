class Instruction:
    def __init__(self,raw_data):
        self.name = raw_data[0]
        self.complete = False
        if raw_data[2] == "at":
            coordinates = raw_data[3].split(",")
            self.x = int(coordinates[0])
            self.y = int(coordinates[1])
            self.complete = True
        elif raw_data[2] == "between":
            self.operator = "between"
            self.requirements = []
            self.requirements.append(raw_data[3])
            self.requirements.append(raw_data[5])
        else:
            self.operator = "from"
            self.requirements = [raw_data[-1]]
            coordinates = raw_data[2].split(",")
            self.offset_x = int(coordinates[0])
            self.offset_y = int(coordinates[1])
            
    def get_pos(self):
        if self.complete == True:
            return (self.x,self.y)
        still_required = []
        for requirement in self.requirements:
            if instructions[requirement].complete == False:
                still_required.append(requirement)
        if len(still_required) > 0:
            return still_required
        
        if self.operator == "between":
            pos1 = instructions[self.requirements[0]].get_pos()
            pos2 = instructions[self.requirements[1]].get_pos()
            
            self.x = int((pos1[0]+pos2[0]) // 2)
            self.y = int((pos1[1]+pos2[1]) // 2)
            self.complete = True
            
        elif self.operator == "from":
            pos = instructions[self.requirements[0]].get_pos()
            self.x = pos[0] + self.offset_x
            self.y = pos[1] + self.offset_y
            self.complete = True
        

instructions = {}
with open("Input.txt") as file:
    for line in file:
        line = line.strip().split(" ")
        location = line[0]
        new_instruction = Instruction(line)
        instructions[location] = new_instruction
        
        
starter_queue = ["SHOVEL"]
to_complete_queue = []

while len(starter_queue) > 0:
    current = starter_queue.pop(0)
    instr = instructions[current]
    reqs = instr.get_pos()
    if type(reqs) == list:
        to_complete_queue.append(current)
        starter_queue += reqs
        
        
while len(to_complete_queue) > 0:
    current = to_complete_queue.pop(-1)
    instr = instructions[current]
    instr.get_pos()
    
print(instructions["SHOVEL"].get_pos())
        

        
        