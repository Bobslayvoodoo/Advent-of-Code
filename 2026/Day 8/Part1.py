with open("Input.txt") as file:
    seed = file.readline().strip().split(" ")[1]
    start = int(file.readline().strip().split(" ")[2])
    length = int(file.readline().strip().split(" ")[2])
    
password_list = list(seed)
N = -1
while len(password_list) < start+length:
    N += 1
    password_list += password_list[N:N+N+1][::-1]
    
start -= 1
print("".join(password_list[start:start+length]))