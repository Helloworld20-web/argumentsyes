isprimequestionmark = int(input("Type number yes: "))
isprime = False

for i in range(2,isprimequestionmark):
    if (isprimequestionmark % i):
        isprime = True
        break


if isprime:
    print("Number is not a prime")

else:
    print("Number is a prime")