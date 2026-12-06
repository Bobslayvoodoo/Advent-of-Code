from itertools import product

class Microwave:
    def get_buttons_result(button_list):
        current_number = 0
        for button in button_list:
            current_number = Microwave.press_button(current_number,button)
        return current_number
    
    def press_button(start,button):
        result = "error"
        # only single digit buttons: works on my machine :D
        if len(button) == 3:
            if start == 0 :
                number_list = []
            else:
                number_list = list(str(start))
                
            number_list.append(button[1])
            result = int("".join(number_list))
            
        elif button[1] == "*":
            result = start * int(button[2])
        elif button[1] == "/":
            result = int(start / int(button[2]))
        elif button[2] == "-":
            number_list = list(str(start))
            for pos, number in enumerate(number_list):
                if number == button[1]:
                    number_list[pos] = button[4]
            result = int("".join(number_list))
        elif button[1] == "o":
            octo = oct(start)
            result = int(octo[2:])
        elif button[1] == "b":
            stringy_number = str(start)
            if len(stringy_number) == 1:
                result = 0
            else:
                result = int(stringy_number[:-1])
            
        return result
            
with open("Input.txt") as file:
    line = file.read()
    buttons = line.strip().split(" ")
    
possible_results = {}

total = 0
for number_of_presses in range(4):
    for combo in product(buttons,repeat=number_of_presses):
        result = Microwave.get_buttons_result(combo)
        if not result in possible_results:
            total += result
            
            possible_results[result] = True
            
print(total)
            