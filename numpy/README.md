# numpy 

Understanding the fundamental of `numpy` .

why `numpy` : 

- In python when we need to train the data, we are not going to relay on loops, and in python they are very slow, if we need to train any data 
- and here is the example : 

**python code**  

```python
# running a loop from 1 to 1 million, let see how much amount of time it takes to count
import time

start_time = time.perf_counter()

for i in range(0, 1_000_001):
    print(i)

end_time = time.perf_counter()

execution_time = end_time - start_time

print(f"Execution time: {execution_time:.4f} seconds")
```  

> [!note]  
> this above python code takes 11.786 seconds to run in my PC. 

But the following `C++` code takes only **7.72804** milliseconds.  

```cpp
#include <iostream>
#include <chrono>

int main() {
    // 1. Record the start time
    auto start = std::chrono::high_resolution_clock::now();

    // 2. Run the loop from 1 to 1,000,000
    // 'volatile' prevents the compiler from optimizing away an empty loop
    volatile long long sum = 0; 
    for (int i = 1; i <= 1000000; ++i) {
        sum += i;
    }

    // 3. Record the end time
    auto end = std::chrono::high_resolution_clock::now();

    // 4. Calculate the duration in microseconds and milliseconds
    auto duration_us = std::chrono::duration_cast<std::chrono::microseconds>(end - start);
    auto duration_ms = std::chrono::duration<double, std::milli>(end - start);

    std::cout << "Time taken: " << duration_us.count() << " microseconds\n";
    std::cout << "Time taken: " << duration_ms.count() << " milliseconds\n";

    return 0;
}
``` 

> this is why I love C++ more then python but still I am learning python because I have started to understand the field of Artificial Inteligence.  

