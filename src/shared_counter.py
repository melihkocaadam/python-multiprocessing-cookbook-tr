from multiprocessing import Pool, Manager, Lock, cpu_count
from time import sleep


def work(n):
    # CPU yoğun iş (örnek olarak kare alma)
    return n * n


def init_globals(_counter, _lock):
    global counter, lock
    counter = _counter
    lock = _lock


def wrapped(n):
    result = work(n)
    with lock:
        counter["done"] += 1
    return result


if __name__ == "__main__":
    with Manager() as m:
        counter = m.dict(done=0)
        lock = m.Lock()

        with Pool(
            processes=cpu_count(),
            initializer=init_globals,
            initargs=(counter, lock),
        ) as pool:
            list(pool.imap(wrapped, range(10_000), chunksize=500))

        print(f"Tamamlanan işler: {counter['done']}")
