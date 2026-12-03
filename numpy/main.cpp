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
