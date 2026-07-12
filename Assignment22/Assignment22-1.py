from multiprocessing import Pool
import time

def SumSquares(N):
    return sum(i * i for i in range(1, N + 1))

def main():
    numbers = [1000000, 2000000, 3000000, 4000000]

    start = time.time()

    with Pool() as p:
        result = p.map(SumSquares, numbers)

    print(result)

    end = time.time()
    print("Execution Time :", end - start)

if __name__ == "__main__":
    main()