"""
Data Types in Python
=====================

Examples from DATATYPES.md
Run this file directly:  python data_types.py

Sections:
    - Numeric   (int, float, complex)
    - Sequence  (str, list, tuple)
    - Boolean   (bool)
    - Set       (set)
    - Dictionary(dict)
"""


# =========================================================
# Numeric Data Type
#   - Integer  (int)
#   - Float    (float)
#   - Complex  (complex)
# =========================================================

# ----- Integer -----
age = 30
roll_number = -7
big_number = 1_000_000            # underscores improve readability

print("--- Integer ---")
print("age            :", age, "->", type(age))
print("roll_number    :", roll_number)
print("big_number     :", big_number)

# ----- Float -----
price = 99.999
discount = 45.5
scientific = 2.5e3                # 2500.0

print("\n--- Float ---")
print("price          :", price, "->", type(price))
print("discount       :", discount)
print("scientific     :", scientific)

# Float precision gotcha
print("0.1 + 0.2      :", 0.1 + 0.2, "(not exactly 0.3)")

# ----- Complex -----
com = 8 + 4j

print("\n--- Complex ---")
print("com            :", com, "->", type(com))
print("real part      :", com.real)
print("imaginary part :", com.imag)


# =========================================================
# Sequence Data Type
#   - String  (str)   -> immutable
#   - List    (list)  -> mutable
#   - Tuple   (tuple) -> immutable
# =========================================================

# ----- String -----
s = "Hello, in the world of AI Engineering"

print("\n--- String ---")
print("s              :", s)
print("s[0]           :", s[0])
print("s[1]           :", s[1])
print("s[-1]          :", s[-1])
print("type(s)        :", type(s))

# Triple-quoted string (multi-line)
message = """This is
a multi-line
string."""
print("message        :\n" + message)

# String is immutable
try:
    s[0] = "h"
except TypeError as e:
    print("immutable      :", e)


# ----- List -----
a = [1, 2, 3]
b = ["Afzal", "Ali", "Haider"]
mixed = ["A", 1, 99.99, "K"]

print("\n--- List ---")
print("a              :", a, "->", type(a))
print("b              :", b)
print("mixed          :", mixed)
print("mixed[1]       :", mixed[1])
print("mixed[-1]      :", mixed[-1])

# Lists are mutable
b.append("Raza")
b[0] = "Afzal Khan"
print("after update   :", b)


# ----- Tuple -----
t1 = (1,)                          # trailing comma is required for 1-element tuple
t2 = ('Geeks', 'For', 'Geeks', 1, 2)

print("\n--- Tuple ---")
print("t1             :", t1, "->", type(t1))
print("t2             :", t2)
print("t2[3]          :", t2[3])
print("t2[-3]         :", t2[-3])

# Tuple is immutable
try:
    t2[0] = "Hello"
except TypeError as e:
    print("immutable      :", e)

# Tuple unpacking
name, age_val, city = ("Afzal", 25, "Delhi")
print("unpacked       :", name, age_val, city)


# =========================================================
# Boolean Data Type
#   - bool : True or False
# =========================================================

is_active = True
is_logged_in = False

print("\n--- Boolean ---")
print("is_active      :", is_active, "->", type(is_active))
print("is_logged_in   :", is_logged_in)
print("10 > 5         :", 10 > 5)
print("10 == 5        :", 10 == 5)
print("bool(0)        :", bool(0))
print("bool(1)        :", bool(1))
print("True + True    :", True + True, "(True behaves like 1)")


# =========================================================
# Set Data Type
#   - set : unordered, mutable, unique elements
# =========================================================

fruits = {"apple", "banana", "cherry", "apple"}    # duplicate 'apple' removed

print("\n--- Set ---")
print("fruits         :", fruits, "->", type(fruits))

fruits.add("mango")
fruits.remove("banana")
print("after add/del  :", fruits)

print("iterating      :")
for f in fruits:
    print("   ", f)

# Set operations
sa = {1, 2, 3}
sb = {3, 4, 5}
print("union          :", sa | sb)
print("intersection   :", sa & sb)
print("difference     :", sa - sb)

# frozenset: immutable set
frozen = frozenset({1, 2, 3})
print("frozenset      :", frozen, "->", type(frozen))


# =========================================================
# Dictionary Data Type
#   - dict : key:value pairs, keys are unique and case-sensitive
# =========================================================

student = {
    "name": "Afzal",
    "age": 25,
    "course": "AI Engineering",
}

print("\n--- Dictionary ---")
print("student        :", student, "->", type(student))
print('student["name"]:', student["name"])
print('get("age")     :', student.get("age"))
print('get("email")   :', student.get("email", "N/A"))

# Adding and updating
student["email"] = "afzal@example.com"
student["age"] = 26
print("after update   :", student)

# Iterating
print("iterating      :")
for key, value in student.items():
    print(f"    {key} => {value}")

# Keys are case-sensitive
print('student["Name"]:', student.get("Name", "not found (case-sensitive)"))


# =========================================================
# type() sanity check on everything
# =========================================================

print("\n--- type() summary ---")
values = [age, price, com, s, a, t2, is_active, fruits, student]
for v in values:
    print(f"    {type(v).__name__:<8} -> {repr(v)}")