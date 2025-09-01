def factorio(numbered):
    if numbered == 0 or numbered == 1:
        return 1
    
    else:
        return numbered * factorio(numbered - 1)
    
number = int(input("Please enter a number: "))

if number < 0:
    print("Dude")

else:
    print(f"The factorial of {number} is {factorio(number)}")