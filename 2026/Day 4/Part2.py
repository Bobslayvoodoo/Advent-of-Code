def check_pattern(barcode,pattern_length):
    pattern = list(barcode[:pattern_length])
    while "?" in pattern:
        current_wildcard_pos = pattern.index("?")
        test_pos = current_wildcard_pos
        while test_pos < len(barcode):
            if barcode[test_pos] != "?":
                pattern[current_wildcard_pos] = barcode[test_pos]
                break
            test_pos += pattern_length
        else:
            pattern[current_wildcard_pos] = "r"
        
    pattern = "".join(pattern)
    for position in range(len(barcode)):
        if barcode[position] != pattern[position%len(pattern)] and barcode[position] != "?":
            return False
    return True
        




big_barcode = []
with open("Input.txt") as file:
    for barcode in file:
        barcode = barcode.strip()
        big_barcode.append(barcode)

big_barcode = "".join(big_barcode)
pattern_length = 1
while pattern_length < len(big_barcode):
    if check_pattern(big_barcode,pattern_length) == True:
        break
    pattern_length += 1

print(pattern_length)

