acc = 2026
with open("Input.txt") as file:
    for line in file:
        line = line.strip()
        if "if" in line:
            line = line[5:].split("if")
            if eval(line[1]):
                acc = eval(line[0])
        else:
            acc = eval(line[5:])
            
            
print(acc)