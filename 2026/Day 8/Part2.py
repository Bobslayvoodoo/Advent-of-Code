# ok run time hooray
# could make it use a sort of binary search method to find N
n_cache = {}
def find_N_from_pos(seed,pos):
    seed_length = len(seed)
    if pos <= seed_length:
        return 0
    
    for interval,answer in n_cache.items():
        if interval[0] <= pos <= interval[1]:
            return answer
    
    
    target = pos - seed_length
    current_n = 1
    length = 0
    while length < target:
        length = ((current_n**2)+current_n)/2
        current_n += 1
    current_n -= 1
    
    
    n_start = get_n_start_pos(seed,current_n)
    n_end = n_start + current_n - 1
    n_cache[(n_start,n_end)] = current_n
    return current_n

def get_n_start_pos(seed,n):
    return (((((n**2)+n)/2) + len(seed)) - n) + 1




with open("Input.txt") as file:
    seed = file.readline().strip().split(" ")[1]
    start = int(file.readline().strip().split(" ")[2])+100000000000000
    length = int(file.readline().strip().split(" ")[2])
    
# find at what N that letter was formed from its position
answer_list = []
for end_pos in range(start,start+length):
    current_position = end_pos
    while current_position >= len(seed):
        current_n = find_N_from_pos(seed,current_position)
        
        n_start_pos = get_n_start_pos(seed,current_n)
        offset_from_start_of_n = current_position - n_start_pos

        my_source_end = (current_n + current_n) - 1
        new_position = my_source_end - offset_from_start_of_n
        current_position = int(new_position)

    answer_list.append(seed[current_position-1])
    
    
print("".join(answer_list))
    