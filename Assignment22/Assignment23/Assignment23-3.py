import multiprocessing
import os

def CountEven(n):
    count = 0
    for i in range(2, n + 1, 2):
        count += 1

    print("Process ID :", os.getpid())
    print("Input Number :", n)
    print("Even Number Count :", count)
    print()

if __name__ == "__main__":
    Data = [1000000, 2000000, 3000000, 4000000]

    with multiprocessing.Pool() as pool:
        pool.map(CountEven, Data)