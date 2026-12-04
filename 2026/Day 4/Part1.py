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
        



total = 0
with open("Input.txt") as file:
    for barcode in file:
        barcode = barcode.strip()
        pattern_length = 1
        while pattern_length < len(barcode):
            if check_pattern(barcode,pattern_length) == True:
                break
            pattern_length += 1
        total += pattern_length
print(total)