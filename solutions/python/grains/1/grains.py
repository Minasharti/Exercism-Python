def square(number):
    if 1 <= number <= 64:
        return 2 ** (number - 1) 
    else:
        raise ValueError("square must be between 1 and 64")



def total():
    total = 1
    for i in range(1, 64):
       number = 2 ** i 
       total += number
    return total

