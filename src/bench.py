from multiprocessing import Pool, cpu_count
from time import perf_counter
from math import sqrt


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    r = int(sqrt(n))
    for d in range(3, r + 1, 2):
        if n % d == 0:
            return False
    return True


def seq_primes(nums):
    return sum(1 for n in nums if is_prime(n))


def par_primes(nums):
    with Pool(processes=cpu_count()) as pool:
        results = pool.imap(is_prime, nums, chunksize=1000)
        return sum(1 for ok in results if ok)


if __name__ == "__main__":
    nums = list(range(2, 200_000))
    start = perf_counter()
    seq = seq_primes(nums)
    t1 = perf_counter() - start

    start = perf_counter()
    par = par_primes(nums)
    t2 = perf_counter() - start

    print(f"Tek çekirdek süre: {t1:.2f}s")
    print(f"{cpu_count()} çekirdekli süre: {t2:.2f}s")
    print(f"Hızlanma: {t1/t2:.2f}x")
