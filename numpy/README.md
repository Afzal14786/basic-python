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

---

# Arrays in NumPy

In this section, we are going to understand how arrays are created using **NumPy** and explore the different ways to create arrays and matrices.

## 1. Creating an Array from an Existing List

The first way to create a NumPy array is by using an existing Python list.

**Example:**

```python
import numpy as np  # Importing NumPy

existing_list = ['saloni', 'kajal', 'rabbani', 'meenal']

print("Printing existing list without converting it into an array:", existing_list)

names_array = np.array(existing_list)

print(names_array)
```

**Output:**

```bash
['saloni' 'kajal' 'rabbani' 'meenal']
```

Here, we use the built-in NumPy function `np.array()` to convert an existing Python list into a NumPy array.

## 2. Creating Arrays with Default Values

NumPy provides several built-in functions to create arrays with default values.

For example, we can create an array containing only zeros and later replace those values with our actual data.

### A. Creating an Array of Zeros

In NumPy, we use the built-in function `np.zeros()` to create an array filled with zeros.

**Syntax:**

```python
np.zeros(size)
```

**Example:**

```python
zero_array = np.zeros(5)

print(zero_array)
```

**Output:**

```bash
[0. 0. 0. 0. 0.]
```

Here, `np.zeros(5)` creates an array of size 5, where every element is initialized with `0`.

### B. Creating an Array of Ones

Similarly, if we want to create an array containing only ones, we can use `np.ones()`.

**Example:**

```python
ones_array = np.ones(3)

print(ones_array)
```

**Output:**

```bash
[1. 1. 1.]
```

Here, `np.ones(3)` creates an array of size 3, where every element is initialized with `1`.

### C. Creating an Array with a Custom Default Value

What if we want to initialize an array with a custom value?

For example, suppose we want every element in the array to have a default value of `10`.

For this, we can use the built-in function `np.full()`.

**Syntax:**

```python
np.full(size, fill_value)
```

**Example:**

```python
default_array = np.full(3, 10)

print(default_array)
```

**Output:**

```bash
[10 10 10]
```

Here, `np.full(3, 10)` creates an array of size 3, where every element is initialized with `10`.

## 3. Creating an Array Within a Specific Range

Sometimes, we want to create an array containing numbers within a specific range.

For this, NumPy provides a built-in function called `np.arange()`.

**Syntax:**

```python
np.arange(start, stop, step)
```

It takes three parameters:

- **start:** Specifies where the sequence should start.
- **stop:** Specifies where the sequence should stop. The stop value is excluded.
- **step:** Determines the difference between consecutive elements.

**Example 1:**

Let's create an array starting from `1` and ending before `10`, with a step size of `2`.

```python
ranged_num = np.arange(1, 10, 2)

print(ranged_num)
```

**Output:**

```bash
[1 3 5 7 9]
```

**Example 2:**

Similarly, let's create an array starting from `1` and ending before `50`, with a step size of `2`.

```python
ranged_num = np.arange(1, 50, 2)

print(ranged_num)
```

**Output:**

```bash
[ 1  3  5  7  9 11 13 15 17 19 21 23 25 27 29 31 33 35 37 39 41 43 45 47 49]
```

> **Note:** The `stop` parameter is always excluded from the resulting array.

## 4. Creating 2D Arrays (Matrices)

So far, we have created one-dimensional arrays. However, NumPy also allows us to create multidimensional arrays.

For example, we can create a **2D array (matrix)** using the same functions discussed above.

The main difference is that instead of passing a single integer as the size, we pass a tuple containing the number of rows and columns.

**Syntax:**

```python
np.zeros((rows, columns))
```

Let's understand this with some examples.

### A. Creating a 2D Array with Zeros

```python
zeros_2d_array = np.zeros((2, 2))

print(zeros_2d_array)
```

**Output:**

```bash
[[0. 0.]
 [0. 0.]]
```

Here, `(2, 2)` represents 2 rows and 2 columns.

### B. Creating a 2D Array with Ones

```python
ones_2d_array = np.ones((2, 2))

print(ones_2d_array)
```

**Output:**

```bash
[[1. 1.]
 [1. 1.]]
```

### C. Creating a 2D Array with a Custom Default Value

Similarly, we can use `np.full()` to create a 2D array with a custom default value.

```python
default_2d_array = np.full((2, 2), 10)

print(default_2d_array)
```

**Output:**

```bash
[[10 10]
 [10 10]]
```

Here:

- `(2, 2)` represents the shape of the array (2 rows and 2 columns).
- `10` represents the default value assigned to every element.

The same concept applies to arrays with other dimensions as well.

## 5. Creating an Identity Matrix

Now, let's understand how to create an identity matrix using NumPy.

An **identity matrix** is a square matrix in which:

- All diagonal elements are `1`.
- All non-diagonal elements are `0`.

For example, a 3 × 3 identity matrix looks like this:

```bash
[[1 0 0]
 [0 1 0]
 [0 0 1]]
```

In NumPy, we can create an identity matrix using the built-in function `np.eye()`.

**Example:**

```python
identity_matrix = np.eye(3)

print(identity_matrix)
```

**Output:**

```bash
[[1. 0. 0.]
 [0. 1. 0.]
 [0. 0. 1.]]
```

Here, `np.eye(3)` creates a 3 × 3 identity matrix.

---

## 6. Summary: What I Have Learned So Far

| NumPy Function | Purpose                                                      |
| -------------- | ------------------------------------------------------------ |
| `np.array()`   | Creates an array from an existing Python list.               |
| `np.zeros()`   | Creates an array filled with zeros.                          |
| `np.ones()`    | Creates an array filled with ones.                           |
| `np.full()`    | Creates an array filled with a custom value.                 |
| `np.arange()`  | Creates an array containing values within a specified range. |
| `np.eye()`     | Creates an identity matrix.                                  |

These are some of the fundamental ways to create arrays and matrices using NumPy.

**Important:** NumPy arrays created using `np.zeros()`, `np.ones()`, and `np.eye()` use floating-point values by default. You can specify an integer data type using `dtype=int`, for example:

```python
np.zeros(5, dtype=int)
```

Output:

```bash
[0 0 0 0 0]
```
