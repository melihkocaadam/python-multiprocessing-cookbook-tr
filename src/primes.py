from multiprocessing import Pool, cpu_count
from math import sqrt
from time import perf_counter


def is_prime(n: int) -> bool:
    """Basit asal sayı kontrolü"""
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    r = int(sqrt(n))
    for d in range(3, r + 1, 2):
        if n % d == 0:
            return False
    return True


def count_primes(nums):
    """Paralel asal sayım"""
    with Pool(processes=cpu_count()) as pool:
        results = pool.imap(is_prime, nums, chunksize=1_000)
        return sum(1 for ok in results if ok)


if __name__ == "__main__":
    numbers = list(range(2, 200_000))
    start = perf_counter()
    total = count_primes(numbers)
    elapsed = perf_counter() - start
    print(f"Asal sayı adedi: {total} | Süre: {elapsed:.2f}s")
