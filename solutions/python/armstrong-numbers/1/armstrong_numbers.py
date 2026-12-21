def is_armstrong_number(number):
    count = 0
    for item in str(number):
        count += 1
    final = 0
    for item in str(number):
        power = int(item) ** count
        final += power
    return final == int(number)

        
    
