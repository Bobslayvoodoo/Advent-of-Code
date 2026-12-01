id_counts = {}

with open("Input.txt") as file:
    for line in file:
        current_id = int(line.strip())
        if current_id in id_counts:
            id_counts[current_id] += 1
        else:
            id_counts[current_id] = 1
            
pairs = list(id_counts.items())
pairs.sort(key=lambda a:a[1],reverse=True)
total = 1
for i in range(3):
    total *= pairs[i][0]
    
print(total)