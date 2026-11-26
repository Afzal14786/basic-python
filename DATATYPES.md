# Data Types In Python

## Index

1. [Types](#types)
2. [Numeric Data Type](#numeric-data-type)
3. [Sequence Data Type](#sequence-data-type)
4. [Boolean Data Type](#boolean-data-type)
5. [Set Data Type](#set-data-type)
6. [Dictionary Data Type](#dictionary-data-type)

## Types

Following are the built-in data types in Python.

- Numeric Data Type
- Boolean Data Type
- Dictionary Data Type
- Set Data Type
- Sequence Data Type

## Numeric Data Type

**Numeric** data types are used to store numeric values. They can be:

- **Integer**
- **Float**
- **Complex**

### Integer Data Type (`int`)

An integer is a whole number (positive, negative, or zero) without any decimal or fractional part. It is represented by the `int` class and is commonly used for counting, indexing, and storing exact quantities.

**Example:**

```python
age = 30
roll_number = -7
big_number = 1_000_000  # underscores improve readability
print(type(age))        # <class 'int'>
print(big_number)       # 1000000
```

### Float Data Type (`float`)

A float is a real number with a floating-point representation. It is written with a decimal point (or using scientific notation) and is used when precision with fractions is required. It is represented by the `float` class.

**Example:**

```python
price = 99.999
discount = 45.5
scientific = 2.5e3   # 2500.0
print(type(price))   # <class 'float'>
print(scientific)    # 2500.0
```

> **Note:** Floats are approximations — `0.1 + 0.2` is not exactly `0.3`. For exact decimal values (e.g., money), use the `decimal` module.

### Complex Data Type (`complex`)

A complex number stores a number with a real part and an imaginary part, where the imaginary part is denoted with `j`. It is represented by the `complex` class and is used in scientific and engineering computations.

**Example:**

```python
com = 8 + 4j
print(type(com))    # <class 'complex'>
print(com.real)     # 8.0
print(com.imag)     # 4.0
```

> See **[code file](./data_types.py)** for more information and examples.

## Sequence Data Type

A sequence is an **ordered** collection of items, which can be of similar or different data types. Elements in a sequence can be accessed using an `index` (starting from `0` from the left, and `-1` from the right).

The following data types fall under the **sequence data type** category:

### 1. String (`str`)

A string is used to store text data. It is represented by the `str` class and can be created using single, double, or triple quotes. Strings are **immutable** — once created, their characters cannot be changed.

**Example:**

```python
s = "Hello, in the world of AI Engineering"
print(s)          # prints the complete line
print(s[0])       # H  (0-based indexing from the left)
print(s[1])       # e
print(s[-1])      # g  (-1 accesses the last character)
print(type(s))    # <class 'str'>

# Triple quotes allow multi-line strings
message = """This is
a multi-line
string."""
print(message)
```

### 2. List (`list`)

A list is an **ordered** and **mutable** collection used to store multiple items in a single variable. Elements can be of different data types, and items can be added, removed, or modified after creation.

**Example:**

```python
a = [1, 2, 3]
print(a)                     # [1, 2, 3]
print(type(a))               # <class 'list'>

b = ["Afzal", "Ali", "Haider"]
mixed = ["A", 1, 99.99, "K"]
print(mixed[1])              # 1
print(mixed[-1])             # K

# Lists are mutable
b.append("Raza")
b[0] = "Afzal Khan"
print(b)                     # ['Afzal Khan', 'Ali', 'Haider', 'Raza']
```

### 3. Tuple (`tuple`)

A tuple is an **ordered** and **immutable** collection used to store multiple items in a single variable. Once a tuple is created, its elements cannot be modified. Elements are accessed using indexing.

> **Important:** A tuple with a single element must include a trailing comma — otherwise, Python treats it as a normal value instead of a tuple.

**Example:**

```python
t1 = (1,)
print(type(t1))    # <class 'tuple'>

t2 = ('Geeks', 'For', 'Geeks', 1, 2)
print(t2[3])       # 1
print(t2[-3])      # Geeks

# Tuples are immutable (this raises an error)
# t2[0] = "Hello"  # TypeError

# Tuple unpacking
name, age, city = ("Afzal", 25, "Delhi")
print(name, age, city)   # Afzal 25 Delhi
```

## Boolean Data Type (`bool`)

A Boolean represents one of two values: **`True`** or **`False`**. It is represented by the `bool` class and is mainly used in conditions and comparisons. Booleans are a subclass of `int`, where `True == 1` and `False == 0`.

**Example:**

```python
is_active = True
is_logged_in = False
print(type(is_active))    # <class 'bool'>

print(10 > 5)             # True
print(10 == 5)            # False
print(bool(0))            # False
print(bool(1))            # True
print(True + True)        # 2  (True behaves like 1)
```

## Set Data Type (`set`)

A set is an **unordered** and **mutable** collection used to store **unique** elements. Duplicate values are automatically removed. Since sets are unordered, elements cannot be accessed using an index — they are usually accessed by iterating over the set.

**Example:**

```python
fruits = {"apple", "banana", "cherry", "apple"}
print(fruits)             # duplicates removed: {'apple', 'banana', 'cherry'}
print(type(fruits))       # <class 'set'>

fruits.add("mango")
fruits.remove("banana")
print(fruits)

# Iterating over a set
for f in fruits:
    print(f)

# Set operations
a = {1, 2, 3}
b = {3, 4, 5}
print(a | b)   # union:        {1, 2, 3, 4, 5}
print(a & b)   # intersection: {3}
print(a - b)   # difference:   {1, 2}
```

> **Note:** Use `frozenset()` when you need an immutable set (e.g., as a dictionary key).

## Dictionary Data Type (`dict`)

A dictionary is used to store data in **key:value** pairs. Each key in a dictionary must be **unique**, and values are accessed using their keys with square brackets `[]` or the `get()` method. Dictionaries are **ordered** (insertion order preserved) and **mutable**.

**Example:**

```python
student = {
    "name": "Afzal",
    "age": 25,
    "course": "AI Engineering"
}

print(student["name"])          # Afzal
print(student.get("age"))       # 25
print(student.get("email", "N/A"))  # N/A (safe access with default)
print(type(student))            # <class 'dict'>

# Adding and updating
student["email"] = "afzal@example.com"
student["age"] = 26
print(student)

# Iterating
for key, value in student.items():
    print(key, "=>", value)
```

> **Note:** Dictionary keys are **case-sensitive** — the same name with different casing (e.g., `"Name"` vs `"name"`) is treated as distinct keys.