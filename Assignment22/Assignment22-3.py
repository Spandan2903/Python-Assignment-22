from multiprocessing import Pool
import math

def PrimeCount(N):
    count = 0

    for num in range(2, N + 1):
        prime = True

        for i in range(2, int(math.sqrt(num)) + 1):
            if num % i == 0:
                prime = False
                break

        if prime:
            count += 1

    return (N, count)

def main():
    numbers = [10000, 20000, 30000, 40000]

    with Pool() as p:
        result = p.map(PrimeCount, numbers)

    for n, count in result:
        print("Prime count between 1 and", n, "=", count)

if __name__ == "__main__":
    main()