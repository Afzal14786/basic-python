# running a loop from 1 to 1 million, let see how much amount of time it takes to count
import time

start_time = time.perf_counter()

for i in range(0, 1_000_001):
    print(i)

end_time = time.perf_counter()

execution_time = end_time - start_time

print(f"Execution time: {execution_time:.4f} seconds")

