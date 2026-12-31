def calculate_floor(strings):
    current_floor = 0
    for string in strings:
        if string.lower() == "u":
            current_floor += 1
        elif string.lower() == "d":
            current_floor -= 1
    
    return current_floor

output = calculate_floor("DDDD")
print(output)