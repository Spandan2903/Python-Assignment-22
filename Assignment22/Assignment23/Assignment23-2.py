import multiprocessing
import os

def OddSum(n):
    s = 0
    for i in range(1, n + 1, 2):
        s += i

    print("Process ID :", os.getpid())
    print("Input Number :", n)
    print("Sum of Odd Numbers :", s)
    print()

if __name__ == "__main__":
    Data = [1000000, 2000000, 3000000, 4000000]

    with multiprocessing.Pool() as pool:
        pool.map(OddSum, Data)