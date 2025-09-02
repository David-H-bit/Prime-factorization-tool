import math

def is_prime(i):
    if i <= 1:
        return False
    for n in range(2, int(math.sqrt(i)) + 1):
        if i % n == 0:
            return False
    return True

def generate_primes(limit):
    primes = []
    for i in range(2, limit + 1):
        if is_prime(i):
            primes.append(i)
    return primes

def prime_factorization(num):
    factors = []
    limit = int(math.sqrt(num)) + 1
    primes = generate_primes(limit)

    for p in primes:
        while num % p == 0:
            factors.append(p)
            num //= p
    if num > 1:
        factors.append(num)
    return factors

def main():
    print("Prime factorization tool")
    while True:
        try:
            num = int(input("Enter a positive integer, enter 0 to quit: "))
        except ValueError:
            print("Enter a valid number please")
            continue

        if num == 0:
            print("Exiting...")
            break
        if num <= 1:
            print("1 cannot be factorized")
            continue

        print(f"Prime factorization of {num}: {prime_factorization(num)}\n")


if __name__ == "__main__":
    main()