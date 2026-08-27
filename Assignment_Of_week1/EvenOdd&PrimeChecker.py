num = int(input("Enter a number: "))

# Even or Odd
if num % 2 == 0:
    print(num, "is an even number")
else:
    print(num, "is an odd number")


# Prime check
if num < 2:
    print(num, "is not a prime number")
else:
    prime = True

    for i in range(2, num):
        if num % i == 0:
            prime = False
            break

    if prime:
        print(num, "is a prime number")
    else:
        print(num, "is not a prime number")