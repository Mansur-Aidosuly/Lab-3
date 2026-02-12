n = list(map(int, input().split()))

isPrime = lambda n: n > 1 and all(n % i != 0 for i in range(2, int(n ** 0.5) + 1))

primes = list(filter(isPrime, n))

if len(primes) > 0:
    print(*primes)
else:
    print("No primes")

