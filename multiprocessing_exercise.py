from datetime import datetime
import multiprocessing
import os
import random
import time


def show_time(worker_number):
    delay = random.uniform(0, 1)
    time.sleep(delay)
    current_time = datetime.now().strftime("%H:%M:%S.%f")
    print(
        f"Worker {worker_number} (PID {os.getpid()}) "
        f"waited {delay:.3f} seconds. Current time: {current_time}",
        flush=True,
    )


if __name__ == "__main__":
    context = multiprocessing.get_context("spawn")
    processes = [
        context.Process(target=show_time, args=(number,))
        for number in range(1, 4)
    ]

    for process in processes:
        process.start()

    for process in processes:
        process.join()
        if process.exitcode != 0:
            raise RuntimeError(f"Worker PID {process.pid} exited with {process.exitcode}.")
