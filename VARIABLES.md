# Variables & Operators In Python

A complete guide to storing values and performing operations on them — with a focus on how these concepts are used in AI and Machine Learning.

## Index

1. [What Is a Variable?](#what-is-a-variable)
2. [Variable Naming Rules](#variable-naming-rules)
3. [Naming Conventions](#naming-conventions)
4. [Assignment](#assignment)
5. [Multiple Assignment & Swapping](#multiple-assignment--swapping)
6. [Dynamic Typing & Reassignment](#dynamic-typing--reassignment)
7. [Objects, References & Identity](#objects-references--identity)
8. [Constants](#constants)
9. [Deleting Variables](#deleting-variables)
10. [What Is an Operator?](#what-is-an-operator)
11. [Arithmetic Operators](#arithmetic-operators)
12. [Comparison Operators](#comparison-operators)
13. [Logical Operators](#logical-operators)
14. [Assignment Operators](#assignment-operators)
15. [Bitwise Operators](#bitwise-operators)
16. [Membership Operators](#membership-operators)
17. [Identity Operators](#identity-operators)
18. [The Ternary (Conditional) Operator](#the-ternary-conditional-operator)
19. [Operator Precedence](#operator-precedence)
20. [Why This Matters for AI](#why-this-matters-for-ai)

---

## What Is a Variable?

A **variable** is a *name* that refers to a value stored in memory. You use it to hold data, reuse it later, and update it when needed.

Think of a variable as a **label attached to a box** — the label is the name, the box holds the value.

```python
age = 25
name = "Afzal"
is_training = True

print(age)          # 25
print(name)         # Afzal
print(is_training)  # True
```

> **Key idea:** In Python, a variable does **not** have a fixed type — it refers to an **object**, and the object has the type. The same variable can point to different types over time.

---

## Variable Naming Rules

Python enforces a set of rules for names (identifiers):

| Rule | Valid ✅ | Invalid ❌ |
|---|---|---|
| Must start with a letter or underscore | `age`, `_temp`, `x1` | `1age`, `2x` |
| Can contain letters, digits, underscores | `my_var2`, `_a_b` | `my-var`, `my var` |
| Cannot be a Python keyword | `value`, `data` | `for`, `if`, `class`, `None` |
| Case-sensitive | `Age` and `age` are different | — |
| No special characters | `total`, `rate` | `total$`, `rate@` |

**Valid names:**

```python
first_name = "Afzal"
_total = 0
x1 = 10
learning_rate = 0.001
```

**Invalid names (these raise a `SyntaxError`):**

```python
# 1name = "Afzal"       # starts with a digit
# my-var = 10           # contains a hyphen
# class = "AI"          # keyword
# total$ = 100          # special character
```

**Check if a word is a keyword:**

```python
import keyword

print(keyword.iskeyword("for"))     # True
print(keyword.iskeyword("total"))   # False
print(keyword.kwlist)               # list of all keywords
```

---

## Naming Conventions

Python follows the **PEP 8** style guide. These are conventions, not rules — but following them makes code readable.

| Type | Convention | Example |
|---|---|---|
| Variable | `snake_case` | `learning_rate`, `total_loss` |
| Constant | `UPPER_SNAKE_CASE` | `MAX_EPOCHS`, `PI` |
| Class | `PascalCase` | `NeuralNetwork`, `DataLoader` |
| "Private" variable | Leading underscore | `_internal_cache` |
| Unused / throwaway | Single underscore | `for _ in range(5):` |

```python
learning_rate = 0.001          # variable — snake_case
BATCH_SIZE = 32                # constant — UPPER_SNAKE_CASE
class LinearRegression:        # class — PascalCase
    pass
```

> **Avoid** single-letter names (except `i`, `j` in loops, or `x`, `y` in math). Use meaningful names — `num_epochs` beats `n`.

---

## Assignment

Use `=` to bind a name to a value. That's it — no type declaration needed.

```python
x = 10
pi = 3.14159
model_name = "ResNet"
is_ready = False
```

You can also assign the **result of an expression**:

```python
width = 1920
height = 1080
pixels = width * height      # 2073600
```

You can reassign as many times as you like:

```python
counter = 0
counter = counter + 1        # 1
counter = counter + 1        # 2
print(counter)               # 2
```

---

## Multiple Assignment & Swapping

### Assign the same value to multiple variables

```python
a = b = c = 0
print(a, b, c)      # 0 0 0
```

### Assign different values in one line (unpacking)

```python
x, y, z = 1, 2, 3
print(x, y, z)      # 1 2 3
```

### Swap variables (Pythonic way — no temp needed)

```python
a = 10
b = 20
a, b = b, a
print(a, b)         # 20 10
```

> In other languages you'd need `temp = a; a = b; b = temp`. In Python the tuple-unpacking trick does it in one line.

### Star unpacking (collect remaining items)

```python
first, *rest = [1, 2, 3, 4, 5]
print(first)     # 1
print(rest)      # [2, 3, 4, 5]

*head, last = [1, 2, 3, 4, 5]
print(head)      # [1, 2, 3, 4]
print(last)      # 5
```

---

## Dynamic Typing & Reassignment

Python is **dynamically typed** — the type belongs to the value, not the variable. A variable can point to any type, and the type can change.

```python
x = 10          # int
print(type(x))  # <class 'int'>

x = "hello"     # now a str — perfectly legal
print(type(x))  # <class 'str'>

x = 3.14        # now a float
print(type(x))  # <class 'float'>
```

> **Trade-off:** Dynamic typing is flexible but means type errors show up at **runtime**, not before. Use type hints (`x: int = 10`) and tools like `mypy` to catch mistakes early — especially in large AI projects.

### Type hints (optional but recommended)

```python
def train(epochs: int, learning_rate: float) -> float:
    return learning_rate * epochs

batch_size: int = 32
accuracy: float = 0.95
```

> Type hints are **not enforced** by Python — they're documentation + tooling support. Your code still runs if you pass the wrong type (until it breaks at runtime).

---

## Objects, References & Identity

A variable in Python is a **reference** (a pointer) to an object in memory — **not** the value itself.

```python
a = [1, 2, 3]
b = a           # b points to the SAME list
b.append(4)

print(a)        # [1, 2, 3, 4]  ← a changed too!
```

To make an independent copy, use `copy()` or slicing:

```python
import copy

a = [1, 2, 3]
b = a.copy()          # shallow copy
c = a[:]              # also a shallow copy
d = copy.deepcopy(a)  # deep copy (for nested structures)

b.append(4)
print(a)   # [1, 2, 3]  ← unchanged
print(b)   # [1, 2, 3, 4]
```

### `is` vs `==`

| Operator | Checks |
|---|---|
| `==` | **Value equality** — do they hold the same content? |
| `is` | **Identity** — are they the *same object* in memory? |

```python
a = [1, 2, 3]
b = [1, 2, 3]

print(a == b)        # True   (same content)
print(a is b)        # False  (different objects)

c = a
print(a is c)        # True   (same object)
```

Use `id()` to see the object's memory address:

```python
print(id(a))
print(id(b))
print(id(c))         # same as id(a)
```

> **Rule of thumb:** Use `==` to compare values. Use `is` only when comparing with `None`, `True`, or `False` (e.g., `if x is None:`).

---

## Constants

Python has **no true constants** — nothing stops you from reassigning a name. By convention, an `UPPER_SNAKE_CASE` name signals "don't change this."

```python
MAX_EPOCHS = 100
LEARNING_RATE = 0.001
INPUT_SHAPE = (224, 224, 3)
```

If you need **enforced** constants:

- Use `typing.Final` (advisory; used by type checkers, not runtime)
- Use `enum.Enum` for fixed sets of choices

```python
from typing import Final

MAX_EPOCHS: Final = 100     # type checkers flag reassignment
```

```python
from enum import Enum

class Activation(Enum):
    RELU = "relu"
    SIGMOID = "sigmoid"
    TANH = "tanh"

print(Activation.RELU)          # Activation.RELU
print(Activation.RELU.value)    # relu
```

---

## Deleting Variables

Use `del` to remove the *binding* between a name and its object. It frees the name; the object is freed only if nothing else refers to it.

```python
x = 100
print(x)      # 100

del x
print(x)      # NameError: name 'x' is not defined
```

You can also delete dictionary keys or list slices:

```python
d = {"a": 1, "b": 2}
del d["a"]
print(d)      # {'b': 2}

nums = [1, 2, 3, 4, 5]
del nums[1:3]
print(nums)   # [1, 4, 5]
```

> You rarely need `del` in normal code — it's mostly used to free large objects (e.g., a big tensor) in memory-constrained training scripts.

---

## What Is an Operator?

An **operator** is a symbol that performs an operation on one or more values (called **operands**).

```python
10 + 5     # + is the operator, 10 and 5 are operands
```

Python groups operators into the following categories:

1. Arithmetic
2. Comparison
3. Logical
4. Assignment
5. Bitwise
6. Membership
7. Identity
8. Ternary (conditional)

---

## Arithmetic Operators

Used for mathematical calculations.

| Operator | Name | Example | Result |
|---|---|---|---|
| `+` | Addition | `10 + 3` | `13` |
| `-` | Subtraction | `10 - 3` | `7` |
| `*` | Multiplication | `10 * 3` | `30` |
| `/` | True division (always float) | `10 / 3` | `3.3333...` |
| `//` | Floor division | `10 // 3` | `3` |
| `%` | Modulus (remainder) | `10 % 3` | `1` |
| `**` | Exponentiation | `10 ** 3` | `1000` |

```python
a = 10
b = 3

print(a + b)    # 13
print(a - b)    # 7
print(a * b)    # 30
print(a / b)    # 3.3333333333333335
print(a // b)   # 3
print(a % b)    # 1
print(a ** b)   # 1000
```

### Important nuances

**True division always returns a float:**

```python
print(10 / 2)       # 5.0  ← note the .0
print(type(10 / 2)) # <class 'float'>
```

**Floor division with negatives rounds toward negative infinity:**

```python
print(-10 // 3)     # -4  (not -3!)
print(-10 % 3)      # 2
```

**Modulus is useful for "is it even?" and cycle logic:**

```python
print(7 % 2 == 0)   # False (odd)
print(8 % 2 == 0)   # True  (even)

# Cycle through colors repeatedly
colors = ["red", "green", "blue"]
for i in range(7):
    print(colors[i % len(colors)])
```

**Exponentiation is right-associative:**

```python
print(2 ** 3 ** 2)   # 512 (2 ** 9), not (2 ** 3) ** 2 = 64
```

---

## Comparison Operators

Used to compare values. Every comparison returns a **`bool`** (`True` or `False`).

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `==` | Equal to | `5 == 5` | `True` |
| `!=` | Not equal to | `5 != 3` | `True` |
| `>` | Greater than | `5 > 3` | `True` |
| `<` | Less than | `5 < 3` | `False` |
| `>=` | Greater than or equal | `5 >= 5` | `True` |
| `<=` | Less than or equal | `5 <= 3` | `False` |

```python
x = 10
y = 20

print(x == y)   # False
print(x != y)   # True
print(x < y)    # True
print(x > y)    # False
print(x <= 10)  # True
print(y >= 25)  # False
```

### Chained comparisons

Python lets you chain comparisons naturally — like in math:

```python
x = 5
print(0 < x < 10)            # True
print(0 < x < 3)             # False

# Equivalent to:
print(0 < x and x < 10)      # True
```

### Comparing different types

- Numbers of different types are comparable: `1 == 1.0` → `True`
- Strings compare **lexicographically** (by Unicode order): `"apple" < "banana"` → `True`
- Comparing incompatible types (e.g., `int` vs `str`) raises `TypeError` for `<`, `>` in Python 3

```python
print("apple" < "banana")     # True
print("Zebra" < "apple")      # True (uppercase Z has lower code point than lowercase a)
print(1 == 1.0)               # True
# print(1 < "2")              # TypeError in Python 3
```

---

## Logical Operators

Used to combine `bool` conditions.

| Operator | Meaning | Returns `True` when... |
|---|---|---|
| `and` | Logical AND | Both operands are truthy |
| `or` | Logical OR | At least one operand is truthy |
| `not` | Logical NOT | Operand is falsy |

```python
x = 10
y = 20

print(x > 5 and y > 15)   # True (both true)
print(x > 50 or y > 15)   # True (one true)
print(not x > 5)          # False
```

### Short-circuit evaluation

Python stops evaluating as soon as the result is known. This is useful for safe checks:

```python
# Safe: only check length if lst is not None
lst = None
if lst is not None and len(lst) > 0:
    print("has items")
else:
    print("empty or None")     # ← this branch runs
```

Because `and` short-circuits on a falsy left side, `len(lst)` is never called — no `TypeError`.

```python
# Common defaults
username = input_name or "guest"    # if input_name is "" → "guest"
```

### Truthiness

Most non-empty, non-zero values are truthy:

| Falsy values | Truthy values |
|---|---|
| `False`, `None`, `0`, `0.0`, `""`, `[]`, `{}`, `set()` | Everything else |

```python
print(bool(0))       # False
print(bool([]))      # False
print(bool(""))      # False
print(bool("hi"))    # True
print(bool([0]))     # True (list has one item)
```

---

## Assignment Operators

Shorthand for `x = x <op> value`.

| Operator | Meaning | Equivalent to |
|---|---|---|
| `=` | Assign | `x = 5` |
| `+=` | Add and assign | `x = x + 5` |
| `-=` | Subtract and assign | `x = x - 5` |
| `*=` | Multiply and assign | `x = x * 5` |
| `/=` | Divide and assign | `x = x / 5` |
| `//=` | Floor-divide and assign | `x = x // 5` |
| `%=` | Modulus and assign | `x = x % 5` |
| `**=` | Exponentiate and assign | `x = x ** 5` |
| `&=` | Bitwise AND and assign | `x = x & 5` |
| `\|=` | Bitwise OR and assign | `x = x \| 5` |
| `^=` | Bitwise XOR and assign | `x = x ^ 5` |
| `>>=` | Right-shift and assign | `x = x >> 5` |
| `<<=` | Left-shift and assign | `x = x << 5` |

```python
x = 10
x += 5
print(x)     # 15

x -= 3
print(x)     # 12

x *= 2
print(x)     # 24

x /= 6
print(x)     # 4.0

x //= 2
print(x)     # 2.0

x **= 3
print(x)     # 8.0
```

> **Note:** Python has no `++` or `--` operators. Use `x += 1` and `x -= 1` instead.

---

## Bitwise Operators

Operate on the **binary representation** of integers, bit by bit.

| Operator | Name | Example | Binary | Result |
|---|---|---|---|---|
| `&` | AND | `5 & 3` | `101 & 011` = `001` | `1` |
| `\|` | OR | `5 \| 3` | `101 \| 011` = `111` | `7` |
| `^` | XOR | `5 ^ 3` | `101 ^ 011` = `110` | `6` |
| `~` | NOT | `~5` | `~000...0101` = `111...1010` | `-6` |
| `<<` | Left shift | `5 << 1` | `101 << 1` = `1010` | `10` |
| `>>` | Right shift | `5 >> 1` | `101 >> 1` = `10` | `2` |

```python
a = 5   # 0b101
b = 3   # 0b011

print(a & b)    # 1   (0b001)
print(a | b)    # 7   (0b111)
print(a ^ b)    # 6   (0b110)
print(~a)       # -6  (two's complement)
print(a << 1)   # 10  (0b1010)
print(a >> 1)   # 2   (0b10)
```

**When you might use them in AI:**

- Packing flags or config options into a single integer
- Fast multiplication/division by powers of 2: `x << 3` is `x * 8`
- Low-level image manipulation (bit-plane slicing)
- Hashing and random seeds

---

## Membership Operators

Check if a value is **inside** a container.

| Operator | Meaning |
|---|---|
| `in` | Value is present |
| `not in` | Value is absent |

```python
fruits = ["apple", "banana", "cherry"]
print("banana" in fruits)          # True
print("mango" in fruits)           # False
print("mango" not in fruits)       # True

text = "hello world"
print("world" in text)             # True
print("World" in text)             # False (case-sensitive)

student = {"name": "Afzal", "age": 25}
print("name" in student)           # True  (checks keys, not values)
print("Afzal" in student)          # False
```

> **Performance tip:** `in` on a **set** or **dict** is O(1) on average; on a **list** it's O(n). For repeated membership checks on large collections, use a set.

```python
# Slow for large lists
labels = list(range(1_000_000))
print(999_999 in labels)           # works, but scans up to a million items

# Fast
label_set = set(labels)
print(999_999 in label_set)        # O(1)
```

---

## Identity Operators

Check whether two names refer to the **same object** in memory (not just equal values).

| Operator | Meaning |
|---|---|
| `is` | Same object |
| `is not` | Different objects |

```python
a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(a == b)       # True   — same value
print(a is b)       # False  — different objects
print(a is c)       # True   — c points to the same object

print(a is not b)   # True
```

### Common use: comparing with `None`

```python
x = None
if x is None:
    print("no value")
```

Use `is None`, **not** `== None`. `is` is correct, faster, and the accepted style.

### A gotcha with small integers and strings

Python **caches** small integers (`-5` to `256`) and interns some short strings, so `is` may accidentally return `True` for equal small values:

```python
a = 100
b = 100
print(a is b)     # True (cached — don't rely on this!)

a = 1000
b = 1000
print(a is b)     # likely False (not cached)
```

> **Never use `is` to check numeric or string equality.** Always use `==`. Reserve `is` for `None`, `True`, `False`, and sentinel objects.

---

## The Ternary (Conditional) Operator

A one-line `if/else` that returns a value.

**Syntax:**

```python
value_if_true if condition else value_if_false
```

```python
age = 20
status = "adult" if age >= 18 else "minor"
print(status)        # adult

# Equivalent long form:
if age >= 18:
    status = "adult"
else:
    status = "minor"
```

**Nested (use sparingly):**

```python
score = 75
grade = "A" if score >= 90 else ("B" if score >= 70 else "C")
print(grade)         # B
```

**In function calls and comprehensions:**

```python
nums = [1, 2, 3, 4, 5]
parity = ["even" if n % 2 == 0 else "odd" for n in nums]
print(parity)        # ['odd', 'even', 'odd', 'even', 'odd']
```

> Prefer readability. If a ternary needs more than one line of thought, use a full `if/else`.

---

## Operator Precedence

When several operators appear in one expression, Python evaluates them in **precedence order** (highest first). Use parentheses to override and to make intent clear.

| Priority | Operators | Notes |
|---|---|---|
| 1 (highest) | `()` | Parentheses |
| 2 | `**` | Exponentiation (right-associative) |
| 3 | `+x`, `-x`, `~x` | Unary plus, minus, bitwise NOT |
| 4 | `*`, `/`, `//`, `%` | Multiplication, division, remainder |
| 5 | `+`, `-` | Addition, subtraction |
| 6 | `<<`, `>>` | Bit shifts |
| 7 | `&` | Bitwise AND |
| 8 | `^` | Bitwise XOR |
| 9 | `\|` | Bitwise OR |
| 10 | `==`, `!=`, `<`, `<=`, `>`, `>=`, `is`, `is not`, `in`, `not in` | Comparisons, identity, membership |
| 11 | `not` | Logical NOT |
| 12 | `and` | Logical AND |
| 13 | `or` | Logical OR |
| 14 (lowest) | `=`, `+=`, `-=`, etc. | Assignment |

```python
print(2 + 3 * 4)         # 14 (not 20) — * before +
print((2 + 3) * 4)       # 20 — parentheses override
print(2 ** 3 ** 2)       # 512 — right-associative
print(not True and False) # False — `not` binds tighter than `and`
print(1 + 2 < 4 and 3 > 2)  # True — arithmetic, then comparisons, then and
```

> **Rule of thumb:** When in doubt, add parentheses. They cost nothing and remove ambiguity for the next reader.

---

## Why This Matters for AI

| Concept | Where you'll use it |
|---|---|
| Variables & type hints | Function signatures for training loops, dataset loaders |
| `int` / `float` arithmetic | Loss computation, gradient updates, metric calculation |
| `**` and `//` | Batching (`len(data) // batch_size`), polynomial features |
| `%` | Splitting data into train/val/test, cycling learning-rate schedules |
| Comparison & logical ops | Filtering DataFrames, masking arrays, early-stopping conditions |
| `+=` on arrays | Accumulating gradients and running loss |
| Membership (`in`) | Fast label lookups with sets, checking keys in a config dict |
| Identity (`is None`) | Checking for missing inputs or optional arguments safely |
| Ternary | Setting defaults (e.g., `lr = user_lr if user_lr else 0.001`) |

### Example: a tiny training step using most operators

```python
# Simulated training loop using variables & operators
EPOCHS = 10                    # constant
LEARNING_RATE = 0.01

weights = 0.5                  # starting weight
running_loss = 0.0

for epoch in range(EPOCHS):
    # fake forward pass
    prediction = weights * 2
    target = 4.0
    loss = (prediction - target) ** 2

    # gradient descent step
    gradient = 2 * (prediction - target)
    weights -= LEARNING_RATE * gradient

    running_loss += loss

    if epoch % 5 == 0:
        print(f"epoch {epoch}: loss = {loss:.4f}")

avg_loss = running_loss / EPOCHS
status = "converged" if avg_loss < 0.1 else "still training"
print(f"final weight = {weights:.3f}, avg_loss = {avg_loss:.4f} ({status})")
```

---

## Summary Cheat Sheet

```python
# Variables
x = 10                      # assign
a = b = c = 0               # chain
x, y = 1, 2                 # unpack
x, y = y, x                 # swap
del x                       # delete binding

# Arithmetic
+  -  *  /  //  %  **

# Comparison
==  !=  <  <=  >  >=

# Logical
and  or  not

# Assignment shortcuts
=  +=  -=  *=  /=  //=  %=  **=  &=  |=  ^=  >>=  <<=

# Bitwise
&  |  ^  ~  <<  >>

# Membership
in  not in

# Identity
is  is not

# Ternary
value_a if condition else value_b
```

---

> **Next:** [Control Flow](#control-flow) *(coming soon)* — `if`, `elif`, `else`, `for`, `while`, `break`, `continue`, and loops over datasets.