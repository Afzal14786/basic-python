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

> [!NOTE]
> The `stop` parameter is always excluded from the resulting array.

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

> [!important]  
> NumPy arrays created using `np.zeros()`, `np.ones()`, and `np.eye()` use floating-point values by default. You can specify an integer data type using `dtype=int`, for example:

```python
np.zeros(5, dtype=int)
```

Output:

```bash
[0 0 0 0 0]
```

---

## arrays properties and functions

### 1. Mathematical Operations on NumPy Arrays

NumPy allows us to perform mathematical operations directly on arrays. These operations are applied **element-wise**, which means the operation is performed on every element of the array.

The common mathematical operators are:

| Operator | Operation      | Description                                  |
| -------- | -------------- | -------------------------------------------- |
| `+`      | Addition       | Adds a value to every element                |
| `-`      | Subtraction    | Subtracts a value from every element         |
| `*`      | Multiplication | Multiplies every element by a value          |
| `/`      | Division       | Divides every element by a value             |
| `//`     | Floor Division | Performs division and rounds the result down |
| `**`     | Power          | Raises every element to a given power        |
| `%`      | Modulus        | Returns the remainder after division         |

#### Example

```python
import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6])

print("Addition:", arr + 2)
print("Subtraction:", arr - 2)
print("Multiplication:", arr * 2)
print("Division:", arr / 2)
print("Floor Division:", arr // 2)
print("Power:", arr ** 2)
print("Modulus:", arr % 2)
```

**Output:**

```bash
Addition: [3 4 5 6 7 8]
Subtraction: [-1  0  1  2  3  4]
Multiplication: [ 2  4  6  8 10 12]
Division: [0.5 1.  1.5 2.  2.5 3. ]
Floor Division: [0 1 1 2 2 3]
Power: [ 1  4  9 16 25 36]
Modulus: [1 0 1 0 1 0]
```

> [!important]  
> Unlike normal Python lists, NumPy arrays allow us to perform mathematical operations on all their elements without using a loop.

---

### 2. Aggregation Functions in NumPy

Aggregation means summarising a given dataset into useful numerical information.

For example, when working with a large dataset, we may want to find:

- The sum of all elements.
- The product of all elements.
- The minimum and maximum values.
- The mean and median.
- The standard deviation and variance.
- The index of the minimum and maximum values.
- The percentile of the dataset.

NumPy provides several built-in aggregation functions to perform these operations easily.

#### Creating a Dataset

```python
import numpy as np

one_D_dataset = np.array([1, 2, 3, 4, 5])

two_D_dataset = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
    [0, 98, 78]
])
```

#### 2.1 Sum — `sum()`

The `sum()` function calculates the sum of all the elements in an array.

```python
print("Sum of 1D dataset:", one_D_dataset.sum())
print("Sum of 2D dataset:", two_D_dataset.sum())
```

**Output:**

```bash
Sum of 1D dataset: 15
Sum of 2D dataset: 221
```

#### 2.2 Mean — `mean()`

The `mean()` function calculates the average of all the elements in an array.

**Formula:**

\[
\bash{Mean} = \frac{\bash{Sum of all elements}}{\bash{Total number of elements}}
\]

```python
print("Mean of 1D dataset:", one_D_dataset.mean())
print("Mean of 2D dataset:", two_D_dataset.mean())
```

**Output:**

```bash
Mean of 1D dataset: 3.0
Mean of 2D dataset: 18.416666666666668
```

#### 2.3 Product — `prod()`

The `prod()` function calculates the product of all the elements in an array.

```python
print("Product of 1D dataset:", one_D_dataset.prod())
print("Product of 2D dataset:", two_D_dataset.prod())
```

**Output:**

```bash
Product of 1D dataset: 120
Product of 2D dataset: 0
```

The product of the 2D array is `0` because one of its elements is zero.

#### 2.4 Minimum — `min()`

The `min()` function returns the smallest value present in an array.

```python
print("Minimum value in 1D dataset:", one_D_dataset.min())
print("Minimum value in 2D dataset:", two_D_dataset.min())
```

**Output:**

```bash
Minimum value in 1D dataset: 1
Minimum value in 2D dataset: 0
```

#### 2.5 Maximum — `max()`

The `max()` function returns the largest value present in an array.

```python
print("Maximum value in 1D dataset:", one_D_dataset.max())
print("Maximum value in 2D dataset:", two_D_dataset.max())
```

**Output:**

```bash
Maximum value in 1D dataset: 5
Maximum value in 2D dataset: 98
```

#### 2.6 Median — `np.median()`

The median is the middle value of a sorted dataset.

For example:

```bash
Dataset: [1, 2, 3, 4, 5]

Median = 3
```

When the dataset contains an even number of elements, the median is the average of the two middle values.

```python
print("Median of 1D dataset:", np.median(one_D_dataset))
print("Median of 2D dataset:", np.median(two_D_dataset))
```

**Output:**

```bash
Median of 1D dataset: 3.0
Median of 2D dataset: 5.5
```

#### 2.7 Mode — `statistics.mode()`

Mode is the value that appears most frequently in a dataset.

Unlike functions such as `sum()` and `mean()`, we can use Python's built-in `statistics` module to calculate the mode.

```python
import statistics
import numpy as np

one_D_dataset = np.array([1, 2, 2, 3, 4, 5])

print("Mode of 1D dataset:", statistics.mode(one_D_dataset.tolist()))
```

**Output:**

```bash
Mode of 1D dataset: 2
```

**Working with a 2D array:**

Before calculating the mode of a 2D array using `statistics.mode()`, we can flatten the array into a 1D array.

The `flatten()` method converts a multidimensional array into a single-dimensional array.

```python
two_D_dataset = np.array([
    [1, 2, 2],
    [3, 2, 4]
])

flattened_array = two_D_dataset.flatten()

print("Flattened array:", flattened_array)

print(
    "Mode of 2D dataset:",
    statistics.mode(flattened_array.tolist())
)
```

**Output:**

```bash
Flattened array: [1 2 2 3 2 4]
Mode of 2D dataset: 2
```

#### 2.8 Index of Minimum Value — `argmin()`

The `argmin()` function returns the index of the smallest element in an array.

```python
print("Index of minimum value in 1D array:", one_D_dataset.argmin())
print("Index of minimum value in 2D array:", two_D_dataset.argmin())
```

For a 1D array, the returned index is straightforward.

```python
arr = np.array([10, 20, 5, 40])

print(arr.argmin())
```

**Output:**

```bash
2
```

The minimum value is `5`, and its index is `2`.

> [!NOTE]
> When working with a multidimensional array, `argmin()` returns the index in the flattened array by default. It does not directly return the row and column.

#### 2.9 Index of Maximum Value — `argmax()`

The `argmax()` function returns the index of the largest element in an array.

```python
print("Index of maximum value in 1D array:", one_D_dataset.argmax())
print("Index of maximum value in 2D array:", two_D_dataset.argmax())
```

For example:

```python
arr = np.array([10, 20, 5, 40])

print(arr.argmax())
```

**Output:**

```bash
3
```

The maximum value is `40`, and its index is `3`.

> [!NOTE]
> Just like `argmin()`, `argmax()` returns the flattened index when used on a multidimensional array without specifying an axis.

#### 2.10 Percentile — `np.percentile()`

A percentile tells us the value below which a given percentage of observations in a dataset falls.

For example:

- The 25th percentile is also known as the first quartile (Q1).
- The 50th percentile is the median (Q2).
- The 75th percentile is also known as the third quartile (Q3).

We use `np.percentile()` to calculate percentiles.

```python
print("5th percentile:", np.percentile(one_D_dataset, 5))
print("9th percentile:", np.percentile(two_D_dataset, 9))
print("50th percentile:", np.percentile(one_D_dataset, 50))
```

> [!important]  
> The percentile argument is expressed as a value between `0` and `100`, not between `0` and `1`.

NumPy uses interpolation by default, so the returned percentile does not necessarily have to be an existing element in the array.

#### 2.11 Standard Deviation — `np.std()`

Standard deviation measures how spread out the values in a dataset are from their mean.

- A smaller standard deviation means the values are closer to the mean.
- A larger standard deviation means the values are more spread out.

```python
print("Standard deviation of 1D array:", np.std(one_D_dataset))
print("Standard deviation of 2D array:", np.std(two_D_dataset))
```

**Output for the 1D array:**

```bash
1.4142135623730951
```

By default, NumPy calculates the population standard deviation (`ddof=0`).

#### 2.12 Variance — `np.var()`

Variance measures how far the values in a dataset are spread out from their mean.

It is calculated as the average of the squared differences between each value and the mean.

**Formula:**

\[
\bash{Variance} = \frac{\sum (x_i - \mu)^2}{N}
\]

Where:

- \(x_i\) = Each individual value.
- \(\mu\) = Mean of the dataset.
- \(N\) = Total number of elements.

```python
print("Variance of 1D array:", np.var(one_D_dataset))
print("Variance of 2D array:", np.var(two_D_dataset))
```

**Output for the 1D array:**

```bash
2.0
```

By default, NumPy calculates population variance (`ddof=0`).

---

### 3. Understanding Array Properties

Before performing operations on an array, it is useful to understand its properties.

NumPy provides several attributes that help us understand the structure and data type of an array.

The important properties are:

- `size`
- `shape`
- `ndim`
- `dtype`

Let's understand each one with examples.

#### 3.1 Size — `size`

The `size` attribute returns the total number of elements present in an array.

It works with both 1D and multidimensional arrays.

**Example with a 1D array:**

```python
import numpy as np

list_num = [1, 2, 3, 4, 5, 6, 4, 5, 8, 8]

numpy_array = np.array(list_num)

print("Size of the array:", numpy_array.size)
```

**Output:**

```bash
Size of the array: 10
```

**Example with a 2D array:**

```python
arr_2d = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print("Size of the 2D array:", arr_2d.size)
```

**Output:**

```bash
Size of the 2D array: 9
```

There are 9 elements in total: 3 rows × 3 columns.

#### 3.2 Shape — `shape`

The `shape` attribute returns the dimensions of an array in the form of a tuple.

For a 1D array, it returns the number of elements.

For a 2D array, it returns the number of rows and columns.

**Example with a 1D array:**

```python
arr_1d = np.array([1, 2, 3, 4, 5])

print("Shape of 1D array:", arr_1d.shape)
```

**Output:**

```bash
(5,)
```

This means the array contains 5 elements.

**Example with a 2D array:**

```python
arr_2d = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print("Shape of 2D array:", arr_2d.shape)
```

**Output:**

```bash
(3, 3)
```

Here:

- The first value (`3`) represents the number of rows.
- The second value (`3`) represents the number of columns.

Therefore, the shape `(3, 3)` means the array has 3 rows and 3 columns.

#### 3.3 Number of Dimensions — `ndim`

The `ndim` attribute returns the number of dimensions (axes) of an array.

For example:

- A 1D array has 1 dimension.
- A 2D array has 2 dimensions.
- A 3D array has 3 dimensions.

**Example:**

```python
array_1d = np.array([1, 2, 3, 4, 5])

array_2d = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

array_3d = np.array([
    [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
])

print("Dimensions of 1D array:", array_1d.ndim)
print("Dimensions of 2D array:", array_2d.ndim)
print("Dimensions of 3D array:", array_3d.ndim)
```

**Output:**

```bash
Dimensions of 1D array: 1
Dimensions of 2D array: 2
Dimensions of 3D array: 3
```

#### 3.4 Data Type — `dtype`

The `dtype` attribute tells us what type of data an array is storing.

For example, an array may contain:

- Integers
- Floating-point numbers
- Unicode strings
- Boolean values

**Example with a string array:**

```python
friends_name = np.array([
    'saloni',
    'gulam_rabbani',
    'firoz',
    'meenal',
    'kajal'
])

print(friends_name.dtype)
```

**Output:**

```bash
<U13
```

Let's understand what `<U13` means:

| Part | Meaning                                                           |
| ---- | ----------------------------------------------------------------- |
| `<`  | Little-endian byte order notation                                 |
| `U`  | Unicode string                                                    |
| `13` | The maximum string length reserved for each element in this array |

Why `13`?

Because `gulam_rabbani` is the longest string in the array, and it contains 13 characters.

> [!important]  
> NumPy automatically determines a suitable data type when creating an array.

For example:

```python
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10.5])

print(arr.dtype)
```

**Output:**

```bash
float64
```

Why does it return `float64` instead of `int64`?

Because the array contains both integers and a floating-point value (`10.5`).

NumPy automatically promotes the integers to a compatible common data type so that all elements can be stored in the same array.

---

### 4. Changing Array Data Types — `astype()`

The `astype()` method is used to convert the data type of an array into another data type.

For example, in normal Python, we can convert a string into an integer using `int()`.

```python
age = '18'

new_age = int(age)

print(new_age)
print(type(new_age))
```

Similarly, NumPy provides the `astype()` method to convert the data type of an entire array.

**Syntax:**

```python
new_array = existing_array.astype(data_type)
```

The `data_type` parameter specifies the data type into which we want to convert the array.

#### Example: Converting Float Values into Integers

```python
double_values = np.array([
    1.1,
    2.5,
    3.5,
    93.87,
    894.564,
    0.25,
    0.651,
    1.58,
    5.54
])

print("Data type before conversion:", double_values.dtype)

print("Original array:", double_values)

# Converting the array into integer values
int_values = double_values.astype(int)

print("Array after conversion:", int_values)

print("Data type after conversion:", int_values.dtype)
```

**Output:**

```bash
Data type before conversion: float64

Original array:
[1.10000e+00 2.50000e+00 3.50000e+00 9.38700e+01 8.94564e+02
 2.50000e-01 6.51000e-01 1.58000e+00 5.54000e+00]

Array after conversion:
[  1   2   3  93 894   0   0   1   5]

Data type after conversion: int64
```

> [!important]  
> When converting floating-point numbers into integers using `astype(int)`, NumPy removes the decimal part. It does not round the values to the nearest integer.

For example:

```bash
2.5  → 2
3.9  → 3
93.87 → 93
```

Also, `astype()` returns a new converted array by default. It does not change the original array.

#### Converting an Array into Strings

We can also convert numerical values into strings.

```python
arr = np.array([10, 20, 30, 40, 50])

string_array = arr.astype(str)

print(string_array)
print(string_array.dtype)
```

---

### 5. Quick Revision

| Attribute / Function | Purpose                                           |
| -------------------- | ------------------------------------------------- |
| `array.size`         | Returns the total number of elements              |
| `array.shape`        | Returns the dimensions of the array as a tuple    |
| `array.ndim`         | Returns the number of dimensions                  |
| `array.dtype`        | Returns the data type of the elements             |
| `array.astype()`     | Converts the array into another data type         |
| `array.sum()`        | Calculates the sum of all elements                |
| `array.prod()`       | Calculates the product of all elements            |
| `array.mean()`       | Calculates the mean                               |
| `np.median()`        | Calculates the median                             |
| `statistics.mode()`  | Calculates the mode                               |
| `array.min()`        | Returns the minimum value                         |
| `array.max()`        | Returns the maximum value                         |
| `array.argmin()`     | Returns the index of the minimum value            |
| `array.argmax()`     | Returns the index of the maximum value            |
| `np.percentile()`    | Calculates a specified percentile                 |
| `np.std()`           | Calculates the standard deviation                 |
| `np.var()`           | Calculates the variance                           |
| `array.flatten()`    | Converts a multidimensional array into a 1D array |

**My key takeaway:** NumPy provides built-in attributes and functions that make it easier to inspect, manipulate, perform mathematical calculations on, and summarise large datasets without writing unnecessary loops.

---

## Indexing & Slicing

### 1. Understanding Indexing in NumPy Arrays

Indexing means accessing a specific element from an array using its position (index).

Python follows **zero-based indexing**, which means indexing starts from `0`, not `1`.

For example:

```python
import numpy as np

dataset = np.array([5, 4, 8, 6, 4, 8, 9, 3, 4, 6, 5])
```

Let's understand the indexing:

| Element | Index |
| ------- | ----- |
| 5       | 0     |
| 4       | 1     |
| 8       | 2     |
| 6       | 3     |
| 4       | 4     |
| 8       | 5     |
| 9       | 6     |
| 3       | 7     |
| 4       | 8     |
| 6       | 9     |
| 5       | 10    |

Suppose we want to access the 4th element from the array.

Since indexing starts from `0`, the 4th element will have index `3`.

```python
print("Getting 4th value:", dataset[3])
```

**Output:**

```bash
Getting 4th value: 6
```

#### Negative Indexing

Python and NumPy also support negative indexing.

Instead of starting from `0` on the left, negative indexing starts from `-1` on the right.

For example:

| Element | Negative Index |
| ------- | -------------- |
| 5       | -1             |
| 6       | -2             |
| 4       | -3             |
| 3       | -4             |
| 9       | -5             |
| 8       | -6             |

**Example:**

```python
print("Getting the last element:", dataset[-1])
print("Getting the 4th element from the back:", dataset[-4])
```

**Output:**

```bash
Getting the last element: 5
Getting the 4th element from the back: 3
```

Negative indexing is useful when we want to access elements from the end of an array without calculating their positive indexes.

---

### 2. Understanding Slicing in NumPy Arrays

Slicing means extracting a specific portion of an array instead of accessing only one element.

Unlike indexing, which returns a specific element, slicing allows us to retrieve multiple elements from an array.

**Syntax:**

```python
array[start : stop : step]
```

Slicing accepts three arguments:

| Argument | Description                                           |
| -------- | ----------------------------------------------------- |
| `start`  | Starting index from where we want to extract elements |
| `stop`   | Ending index where slicing stops (excluded)           |
| `step`   | Number of positions to move between selected elements |

Let's understand with an example:

```python
import numpy as np

dataset = np.array([5, 4, 8, 6, 4, 8, 9, 3, 4, 6, 5])

print("Slicing from index 3 to 5:", dataset[3:5:1])
```

**Output:**

```bash
[6 4]
```

Here:

- `3` is the starting index.
- `5` is the stopping index (excluded).
- `1` means we move one position at a time.

Therefore, we get the elements at index `3` and index `4`.

#### Slicing with Negative Indexing

We can also use negative indexes while slicing an array.

For example:

```python
print("Slicing using negative indexing:", dataset[-1:5:-1])
```

**Output:**

```bash
[5 6 4 3 9]
```

Here:

- `-1` means we start from the last element.
- `5` is the stopping index (excluded).
- `-1` means we move backwards, one position at a time.

#### Slicing Without Specifying All Arguments

We don't always need to provide all three arguments.

NumPy uses default values when arguments are omitted.

```python
# Get all elements from index 3 onwards
print(dataset[3:])

# Get elements from the beginning up to index 5 (excluded)
print(dataset[:5])

# Get all elements
print(dataset[:])

# Get every second element
print(dataset[::2])

# Reverse the entire array
print(dataset[::-1])
```

> [!important]  
> The stop index is always excluded from the resulting slice. A negative step allows us to traverse the array backwards.

---

### 3. Understanding Fancy Indexing

Fancy indexing allows us to select multiple elements from an array by providing their indexes in the form of a list or another integer array.

Unlike normal indexing, where we generally access one element at a time, fancy indexing lets us select multiple specific positions in a single operation.

**Example:**

```python
import numpy as np

dataset = np.array([5, 4, 8, 6, 4, 8, 9, 3, 4, 6, 5])

# Selecting multiple indexes at the same time
print("Getting multiple elements:", dataset[[0, 5, 4, 9]])
```

**Output:**

```bash
Getting multiple elements: [5 8 4 6]
```

Let's understand how it works:

| Index | Selected Element |
| ----- | ---------------- |
| 0     | 5                |
| 5     | 8                |
| 4     | 4                |
| 9     | 6                |

We pass the required indexes inside a list, and NumPy returns the corresponding elements in the same order.

**Another example:**

```python
indexes = [1, 3, 6]

selected_elements = dataset[indexes]

print(selected_elements)
```

**Output:**

```bash
[4 6 9]
```

> [!important]  
> Fancy indexing creates a copy of the selected data rather than returning a view of the original array.

---

### 4. Understanding Boolean Masking

Boolean masking means applying a condition to an array and selecting only those elements that satisfy that condition.

In simple words, we can filter an array based on certain conditions.

For example, suppose we have a dataset and want to retrieve only the elements that are divisible by `2`.

We can use boolean masking to achieve this.

**Example:**

```python
import numpy as np

dataset = np.array([5, 4, 8, 6, 4, 8, 9, 3, 4, 6, 5])

# Getting only those elements that are divisible by 2
print(
    "Boolean masking:",
    dataset[dataset % 2 == 0]
)
```

**Output:**

```bash
Boolean masking: [4 8 6 4 8 4 6]
```

Let's understand what is happening here:

First, consider this condition:

```python
dataset % 2 == 0
```

This checks whether each element is divisible by `2`.

It returns a Boolean array containing `True` or `False`.

**Example:**

```python
print(dataset % 2 == 0)
```

**Output:**

```bash
[False  True  True  True  True  True False False  True  True False]
```

Now, when we pass this Boolean array inside the original array:

```python
dataset[dataset % 2 == 0]
```

NumPy selects only those elements where the corresponding Boolean value is `True`.

#### More Examples of Boolean Masking

**Example 1: Getting elements greater than 5**

```python
print(dataset[dataset > 5])
```

**Output:**

```bash
[8 6 8 9 6]
```

**Example 2: Getting elements less than 5**

```python
print(dataset[dataset < 5])
```

**Output:**

```bash
[4 4 3 4]
```

**Example 3: Getting elements equal to 5**

```python
print(dataset[dataset == 5])
```

**Output:**

```bash
[5 5]
```

**Example 4: Getting elements divisible by both 2 and 3**

```python
print(dataset[(dataset % 2 == 0) & (dataset % 3 == 0)])
```

**Output:**

```bash
[6 6]
```

> [!important]  
> When combining multiple conditions in NumPy Boolean masking:

- Use `&` for AND.
- Use `|` for OR.
- Use `~` for NOT.
- Put each individual condition inside parentheses.

For example:

```python
# Elements greater than 3 AND less than 9
print(dataset[(dataset > 3) & (dataset < 9)])

# Elements equal to 3 OR equal to 9
print(dataset[(dataset == 3) | (dataset == 9)])
```

---

### 5. Quick Revision

| Concept           | Purpose                             | Example                |
| ----------------- | ----------------------------------- | ---------------------- |
| Indexing          | Access a specific element           | `dataset[3]`           |
| Negative Indexing | Access elements from the end        | `dataset[-1]`          |
| Slicing           | Extract a portion of an array       | `dataset[2:6]`         |
| Fancy Indexing    | Select multiple specific indexes    | `dataset[[0, 2, 4]]`   |
| Boolean Masking   | Filter elements based on conditions | `dataset[dataset > 5]` |

**My key takeaway:**

- **Indexing:** Getting one specific element.
- **Slicing:** Getting a continuous or regularly spaced portion of an array.
- **Fancy Indexing:** Getting multiple elements using their specific indexes.
- **Boolean Masking:** Filtering elements based on one or more conditions.

These concepts are important because they allow us to access, extract, and filter data efficiently without writing unnecessary loops.

---

## Reshaping & Manipulating

### 1. Understanding Reshaping in NumPy

Reshaping means changing the structure or dimensions of an array without changing the actual data stored inside it.

In simple words, imagine we have a 1D array containing 12 elements, and we want to arrange those elements into a matrix with 3 rows and 4 columns.

That's exactly what reshaping does!

**Syntax:**

```python
array.reshape(rows, columns)
```

We can also pass the dimensions as a tuple:

```python
array.reshape((rows, columns))
```

#### Example: Converting a 1D Array into a 2D Array

```python
import numpy as np

dataset = np.array([1, 2, 5, 4, 8, 9, 6, 2, 3, 4, 7, 6])

# Reshaping the 1D array into a 2D array
reshaped_data = dataset.reshape(3, 4)

print("Original array:\n", dataset)

print("\nReshaped array:\n", reshaped_data)
```

**Output:**

```bash
Original array:
[1 2 5 4 8 9 6 2 3 4 7 6]

Reshaped array:
[[1 2 5 4]
 [8 9 6 2]
 [3 4 7 6]]
```

Here, we converted our 1D array into a 2D array containing 3 rows and 4 columns.

Let's understand what happened:

- Original array: 12 elements.
- New shape: `(3, 4)`.
- Total elements required: `3 * 4 = 12`.

Everything matches!

**Technical conversation:**

```bash
Developer: NumPy, can you arrange these 12 elements into 3 rows and 4 columns?

NumPy: Sure! 3 × 4 = 12. Everything fits perfectly.

Developer: What about 4 rows and 2 columns?

NumPy: Bro, where did the other 4 elements go? 💀
```

#### Important Rule: Number of Elements Must Match

When reshaping an array, the total number of elements must remain the same.

For example:

```python
dataset = np.array([1, 2, 5, 4, 8, 9, 6, 2, 3, 4, 7, 6])

# This works because 6 * 2 = 12 elements
print(dataset.reshape(6, 2))

# This also works because 4 * 3 = 12 elements
print(dataset.reshape(4, 3))

# This will raise a ValueError because 4 * 2 = 8, not 12
# print(dataset.reshape(4, 2))
```

**Remember:**

```bash
Original array elements = New shape's total elements

12 = 3 × 4  ✅
12 = 6 × 2  ✅
12 = 4 × 2  ❌
```

NumPy doesn't create or delete elements during reshaping. It only changes how the existing elements are arranged.

#### Reshaping into More Than Two Dimensions

Reshaping is not limited to 2D arrays. We can also create 3D or higher-dimensional arrays, provided the total number of elements matches.

```python
dataset = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])

# Reshaping into a 3D array
reshaped_3d = dataset.reshape(2, 2, 3)

print(reshaped_3d)
print("Shape:", reshaped_3d.shape)
print("Dimensions:", reshaped_3d.ndim)
```

**Output:**

```bash
[[[ 1  2  3]
  [ 4  5  6]]

 [[ 7  8  9]
  [10 11 12]]]

Shape: (2, 2, 3)
Dimensions: 3
```

Here:

- `2` represents the number of blocks.
- `2` represents the number of rows in each block.
- `3` represents the number of columns in each block.

Total elements:

```bash
2 × 2 × 3 = 12
```

#### Using `-1` in Reshaping

NumPy also provides a convenient way to reshape arrays without manually calculating one of the dimensions.

We can pass `-1` as one of the dimensions, and NumPy automatically calculates the missing dimension.

For example:

```python
dataset = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])

reshaped_data = dataset.reshape(-1, 3)

print(reshaped_data)
print("Shape:", reshaped_data.shape)
```

**Output:**

```bash
[[ 1  2  3]
 [ 4  5  6]
 [ 7  8  9]
 [10 11 12]]

Shape: (4, 3)
```

How did NumPy calculate this?

We provided:

```bash
Total elements = 12
Columns = 3
Rows = ?
```

Therefore:

```bash
Rows = 12 / 3 = 4
```

So NumPy automatically converted `-1` into `4`.

> [!important]  
> We can use `-1` for only one dimension in a reshape operation. NumPy needs enough information to determine the missing dimension.

---

### 2. Understanding `ravel()` in NumPy

The `ravel()` method converts a multidimensional array into a single-dimensional (1D) array.

In simple words, it takes all the elements from a 2D or multidimensional array and arranges them into one continuous 1D array.

**Syntax:**

```python
array.ravel()
```

#### Example

```python
import numpy as np

multi_dataset = np.array([
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12]
])

raveled_data = multi_dataset.ravel()

print("Original dataset:\n", multi_dataset)

print("\nRaveled dataset:\n", raveled_data)

print("\nOriginal dataset shape:", multi_dataset.shape)
print("Raveled dataset shape:", raveled_data.shape)
```

**Output:**

```bash
Original dataset:
[[ 1  2  3  4]
 [ 5  6  7  8]
 [ 9 10 11 12]]

Raveled dataset:
[ 1  2  3  4  5  6  7  8  9 10 11 12]

Original dataset shape: (3, 4)
Raveled dataset shape: (12,)
```

Notice that the original array still has the shape `(3, 4)`, whereas the raveled array has the shape `(12,)`.

> [!important]  
> `ravel()` does not modify the original array's shape. It returns a new 1D array.

#### Understanding View Behaviour in `ravel()`

One important thing to understand about `ravel()` is that it returns a **view whenever possible**.

What is a view?

A view is another way of looking at the same underlying data stored in memory.

This means that modifying an element through the returned view can also modify the original array.

Let's understand with an example:

```python
multi_dataset = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

raveled_data = multi_dataset.ravel()

# Modifying the first element of the raveled array
raveled_data[0] = 100

print("Raveled array:\n", raveled_data)

print("\nOriginal array:\n", multi_dataset)
```

**Output:**

```bash
Raveled array:
[100   2   3   4   5   6]

Original array:
[[100   2   3]
 [  4   5   6]]
```

Why did the original array also change?

Because `ravel()` returned a view in this example. Both arrays refer to the same underlying data.

**Technical conversation:**

```bash
Developer: I modified the raveled array. Why did the original array change?

NumPy: Because you and I are looking at the same data!

Developer: So, it's a shared memory situation?

NumPy: Exactly. Shared memory, shared consequences. 💀
```

> [!important]  
> `ravel()` returns a view when possible, but it can return a copy when the original array's memory layout does not allow a view.

---

### 3. Understanding `flatten()` in NumPy

The `flatten()` method also converts a multidimensional array into a 1D array.

At first glance, `flatten()` and `ravel()` look almost identical because both produce a flattened array.

However, there is one important difference.

**`flatten()` always returns a copy of the original array's data.**

This means that modifying the flattened array will never modify the original array.

**Syntax:**

```python
array.flatten()
```

#### Example

```python
import numpy as np

multi_dataset = np.array([
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12]
])

flattened_data = multi_dataset.flatten()

print("Original dataset:\n", multi_dataset)

print("\nFlattened dataset:\n", flattened_data)

print("\nOriginal dataset shape:", multi_dataset.shape)
print("Flattened dataset shape:", flattened_data.shape)
```

**Output:**

```bash
Original dataset:
[[ 1  2  3  4]
 [ 5  6  7  8]
 [ 9 10 11 12]]

Flattened dataset:
[ 1  2  3  4  5  6  7  8  9 10 11 12]

Original dataset shape: (3, 4)
Flattened dataset shape: (12,)
```

Just like `ravel()`, the original array's shape remains unchanged.

#### Understanding Copy Behaviour in `flatten()`

Let's modify an element in the flattened array and check whether the original array changes.

```python
multi_dataset = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

flattened_data = multi_dataset.flatten()

# Modifying the first element of the flattened array
flattened_data[0] = 100

print("Flattened array:\n", flattened_data)

print("\nOriginal array:\n", multi_dataset)
```

**Output:**

```bash
Flattened array:
[100   2   3   4   5   6]

Original array:
[[1 2 3]
 [4 5 6]]
```

Notice that the original array still contains `1`, even though we changed the first element of the flattened array to `100`.

Why?

Because `flatten()` creates an independent copy of the original array's data.

**Technical conversation:**

```bash
Developer: I modified the flattened array. Why didn't the original change?

NumPy: Because I created a separate copy for you.

Developer: So, I can modify it without worrying about the original?

NumPy: Exactly! Your data, your responsibility. 😂
```

---

### 4. Difference Between `reshape()`, `ravel()` and `flatten()`

These three methods are important when working with multidimensional arrays, but each serves a different purpose.

| Method      | Purpose                  | Returns                            | Modifies original shape? |
| ----------- | ------------------------ | ---------------------------------- | ------------------------ |
| `reshape()` | Changes array dimensions | View when possible, otherwise copy | No                       |
| `ravel()`   | Converts array into 1D   | View when possible, otherwise copy | No                       |
| `flatten()` | Converts array into 1D   | Always a copy                      | No                       |

Let's understand their memory behaviour:

**1. `reshape()`**

- Changes the structure of an array.
- Returns a view whenever possible.
- May return a copy when a view is not possible.
- Changing elements in a returned view can affect the original array.

**2. `ravel()`**

- Converts a multidimensional array into a 1D array.
- Returns a view whenever possible.
- May return a copy when necessary.
- Changing elements in a returned view can affect the original array.

**3. `flatten()`**

- Converts a multidimensional array into a 1D array.
- Always returns a copy.
- Changes made to the returned array do not affect the original array.

---

### 5. Quick Revision

| Function         | What it does                                                  | Example              |
| ---------------- | ------------------------------------------------------------- | -------------------- |
| `reshape()`      | Changes the dimensions of an array                            | `arr.reshape(3, 4)`  |
| `reshape(-1, 3)` | Automatically calculates the missing dimension                | `arr.reshape(-1, 3)` |
| `ravel()`        | Converts a multidimensional array into 1D                     | `arr.ravel()`        |
| `flatten()`      | Converts a multidimensional array into an independent 1D copy | `arr.flatten()`      |

**My key takeaway:**

- **Reshaping:** Changing the structure or dimensions of an array without changing its number of elements.
- **Raveling:** Converting a multidimensional array into a 1D array, returning a view whenever possible.
- **Flattening:** Converting a multidimensional array into an independent 1D copy.

**Remember this technical meme:**

```bash
reshape()  → Change the structure.
ravel()    → Make it flat, share memory when possible.
flatten()  → Make it flat, create a separate copy.

NumPy: Same data, different structure. Choose wisely! 🚀
```
