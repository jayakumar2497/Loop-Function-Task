count = 0
print("Prime numbers between 1 and 100 are:")

for num in range(2, 101):  # start from 2, since 1 is not a prime number
    is_prime = True
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        print(num, end=" ")
        count += 1

print("\nTotal number of prime numbers between 1 and 100:", count)
